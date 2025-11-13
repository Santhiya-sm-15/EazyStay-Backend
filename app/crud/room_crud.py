from typing import List
from fastapi import HTTPException, UploadFile
from sqlalchemy.orm import Session
from app.models.room_model import Amenity, Room, RoomAmenity, RoomType
from app.schemas.room_schema import AmenityBase, AmenityUpdate, RoomTypeBase, RoomTypeUpdate
from app.utils.github_storage import github_storage
from app.utils.helpers import upload_image_to_github

async def addRoom(room_type_id:int,price:float,capacity:int,details:str,status:str, image:UploadFile,amenities:List[int],db:Session): 
    # Upload image to GitHub
    image_url = await upload_image_to_github(image, folder="rooms", filename=image.filename)

    if not image_url:
        raise HTTPException(status_code=500,detail="Image upload failed")

    selected_amenities = db.query(Amenity).filter(Amenity.id.in_(amenities)).all() 
    new_room = Room( 
        room_type_id=room_type_id, 
        price=price, 
        status=status, 
        capacity=capacity, 
        details=details, 
        image_url=image_url, 
        amenities=selected_amenities 
    ) 
    db.add(new_room) 
    db.commit() 
    db.refresh(new_room) 
    return new_room

def updateRoom(room_id: int, room_type_id: int, price: float, status: str, capacity: int, details: str,db: Session):
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")

    if room_type_id: 
        room.room_type_id = room_type_id
    if price: 
        room.price = price
    if status: 
        room.status = status
    if capacity: 
        room.capacity = capacity
    if details:
        room.details = details
    db.commit()
    db.refresh(room)
    return room

async def updateRoomImage(room_id: int,image: UploadFile,db: Session):
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")

    old_image_url = room.image_url

    #Upload new image to GitHub
    content = await image.read()
    new_image_url = github_storage.update_image(
        old_file_path=old_image_url,
        new_file_content=content,
        new_file_name=image.filename,
        folder="rooms"
    )

    if not new_image_url:
        raise HTTPException(status_code=500, detail="Image upload failed")
    
    room.image_url = new_image_url
    db.commit() 
    db.refresh(room)

    return {"message": "Image updated successfully", "new_image_url": new_image_url}

def getAllRooms(db:Session):
    rooms=db.query(Room).all()
    if not rooms:
        raise HTTPException(status_code=404,detail="No rooms found")
    return rooms

def getRoomById(room_id:int,db:Session):
    room=db.query(Room).filter(Room.id==room_id).first()
    if not room:
        raise HTTPException(status_code=404,detail="Room not found")
    return room

def deleteRoom(room_id:int,db:Session):
    room=db.query(Room).filter(Room.id==room_id).first()
    if not room:
        raise HTTPException(status_code=404,detail="Room not found")
    db.delete(room)
    db.commit()
    return {"message":"Room deleted successfully"}

def searchRooms(column: str, value: str, db: Session):
    column_map = {
        "Room Type": RoomType.type_name,
        "Status": Room.status,
        "Max price": Room.price,
        "Min price": Room.price,
        "Capacity": Room.capacity
    }

    col = column_map[column]
    query = db.query(Room).join(RoomType, Room.room_type_id == RoomType.id, isouter=True)

    if column == "Max price":
        results = query.filter(col <= float(value)).all()
    elif column == "Min price":
        results = query.filter(col >= float(value)).all()
    elif column == "Capacity":
        results = query.filter(col == int(value)).all()
    else:
        results = query.filter(col.ilike(f"%{value}%")).all()

    if not results:
        raise HTTPException(status_code=404, detail="No matching rooms found")

    return results

def searchRoomsByPrice(min_price:float,max_price:float,db:Session):
    rooms=db.query(Room).filter(Room.price>=min_price,Room.price<=max_price).all()
    if not rooms:
        raise HTTPException(status_code=404, detail="No matching rooms found")
    return rooms

def addRoomType(room_type:RoomTypeBase,db:Session):
    existing_room_type = db.query(RoomType).filter(RoomType.type_name==room_type.type_name).first()
    if existing_room_type:
        raise HTTPException(status_code=403,detail="Room type already created")
    if room_type.description:
        new_room_type=RoomType(
            type_name=room_type.type_name,
            description=room_type.description
        )   
    else:
        new_room_type=RoomType(type_name=room_type.type_name)
    db.add(new_room_type)
    db.commit()
    db.refresh(new_room_type)
    return new_room_type

def getRoomTypeById(room_type_id:int,db:Session):
    room_type=db.query(RoomType).filter(RoomType.id==room_type_id).first()
    if not room_type:
        raise HTTPException(status_code=404,detail="Room Type not found")
    return room_type

def getAllRoomTypes(db:Session):
    room_types=db.query(RoomType).all()
    if not room_types:
        raise HTTPException(status_code=404,detail="No Room Types found")
    return room_types

def updateRoomType(room_type_id:int,room_type_detail:RoomTypeUpdate,db:Session):
    room_type=db.query(RoomType).filter(RoomType.id==room_type_id).first()
    if not room_type:
        raise HTTPException(status_code=404,detail="Room Type not found")
    if room_type_detail.type_name:
        room_type.type_name=room_type_detail.type_name
    if room_type_detail.description:
        room_type.description=room_type_detail.description
    db.commit()
    db.refresh(room_type)
    return room_type

def deleteRoomType(room_type_id:int,db:Session):
    room_type=db.query(RoomType).filter(RoomType.id==room_type_id).first()
    if not room_type:
        raise HTTPException(status_code=404,detail="Room Type not found")
    db.delete(room_type)
    db.commit()
    return {"message":"Room Type deleted successfully"}

def addAmenity(amenity:AmenityBase,db:Session):
    existing_amenity = db.query(Amenity).filter(Amenity.name==amenity.name).first()
    if existing_amenity:
        raise HTTPException(status_code=403,detail="Amenity already created")
    new_amenity=Amenity(
        name=amenity.name,
        description=amenity.description
    )
    db.add(new_amenity)
    db.commit()
    db.refresh(new_amenity)
    return new_amenity

def getAmenityById(amenity_id:int,db:Session):
    amenity=db.query(Amenity).filter(Amenity.id==amenity_id).first()
    if not amenity:
        raise HTTPException(status_code=404,detail="Amenity not found")
    return amenity

def getAllAmenity(db:Session):
    amenities=db.query(Amenity).all()
    if not amenities:
        raise HTTPException(status_code=404,detail="No Amenities found")
    return amenities

def updateAmenity(amenity_id:int,amenity_detail:AmenityUpdate,db:Session):
    amenity=db.query(Amenity).filter(Amenity.id==amenity_id).first()
    if not amenity:
        raise HTTPException(status_code=404,detail="Amenity not found")
    if amenity_detail.name:
        amenity.name=amenity_detail.name
    if amenity_detail.description:
        amenity.description=amenity_detail.description
    db.commit()
    db.refresh(amenity)
    return amenity

def deleteAmenity(amenity_id:int,db:Session):
    amenity=db.query(Amenity).filter(Amenity.id==amenity_id).first()
    if not amenity:
        raise HTTPException(status_code=404,detail="Amenity not found")
    db.delete(amenity)
    db.commit()
    return {"message":"Amenity deleted successfully"}

def addAmenityToRoom(room_id:int,amenity_id:int,db:Session):
    room=db.query(Room).filter(Room.id==room_id).first()
    if not room:
        raise HTTPException(status_code=404,detail="Room not found")
    amenity=db.query(Amenity).filter(Amenity.id==amenity_id).first()
    if not amenity:
        raise HTTPException(status_code=404,detail="Amenity not found")
    room_amenity = db.query(RoomAmenity).filter(RoomAmenity.amenity_id==amenity_id,RoomAmenity.room_id==room_id).first()
    if room_amenity:
        raise HTTPException(status_code=403,detail="Room with this amenity is already added")
    db.add(RoomAmenity(room_id=room_id,amenity_id=amenity_id))
    db.commit()
    return {"message":f"Room {room_id} with Amenity {amenity_id} is added successfully."}

def removeAmenityFromRoom(room_id:int,amenity_id:int,db:Session):
    room=db.query(Room).filter(Room.id==room_id).first()
    if not room:
        raise HTTPException(status_code=404,detail="Room not found")
    amenity=db.query(Amenity).filter(Amenity.id==amenity_id).first()
    if not amenity:
        raise HTTPException(status_code=404,detail="Amenity not found")
    room_amenity = db.query(RoomAmenity).filter(RoomAmenity.amenity_id==amenity_id,RoomAmenity.room_id==room_id).first()
    if not room_amenity:
        raise HTTPException(status_code=403,detail="Room with this amenity is not found")
    db.delete(room_amenity)
    db.commit()
    return {"message":f"Room {room_id} with Amenity {amenity_id} is deleted successfully."}