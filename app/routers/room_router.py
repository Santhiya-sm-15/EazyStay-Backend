import os
from typing import List, Literal, Optional
from fastapi import APIRouter, Depends, File, HTTPException, Query, UploadFile, status
from sqlalchemy.orm import Session
from app.auth.jwt_handler import require_scope
from app.crud.room_crud import addAmenity, addAmenityToRoom, addRoom, addRoomType, deleteAmenity, deleteRoom, deleteRoomType, getAllAmenity, getAllRoomTypes, getAllRooms, getAmenityById, getRoomById, getRoomTypeById, removeAmenityFromRoom, searchRooms, searchRoomsByPrice, updateAmenity, updateRoom, updateRoomImage, updateRoomType
from app.core.dependencies import get_db
from app.schemas.room_schema import AmenityBase, AmenityResponse, AmenityUpdate, RoomBase, RoomCreate, RoomResponse,RoomTypeBase, RoomTypeResponse, RoomTypeUpdate, RoomUpdate

room_router = APIRouter(prefix="/rooms", tags=["Rooms"])
room_type_router = APIRouter(prefix="/room-types", tags=["Room Types"])
amenity_router = APIRouter(prefix="/amenities", tags=["Amenities"])

@room_router.post("/create",response_model=RoomResponse,status_code=status.HTTP_201_CREATED,description="Create a new room with its type, price, status, amenities, capacity, and details. Admin-only access.",dependencies=[Depends(require_scope(["admin:full"]))])
async def create_room(params:RoomCreate=Depends(),amenities: List[int] = Query(...), db: Session = Depends(get_db) ):
    room_type_id=params.room_type_id
    price=params.price
    capacity=params.capacity
    details=params.details
    image=params.image
    status=params.status
    ext = os.path.splitext(image.filename)[1].lower()
    if ext not in {".jpg", ".jpeg", ".png"}:
        raise HTTPException(status_code=400, detail="Invalid file type")
    return await addRoom(room_type_id, price, capacity, details,status, image,amenities,db)

@room_router.get("/search",response_model=List[RoomResponse],description="Search rooms based on attributes such as Room Type, Status, Capacity, or Price Range.")
def search_rooms(column: str = Query(..., description="Column to search (Room type, Status, Details, etc.)",enum=["Room Type","Status","Capacity","Min price","Max price"]),value: str = Query(..., description="Value to search for in the selected column"),db: Session = Depends(get_db)):
    return searchRooms(column, value, db)

@room_router.get("/search-by-price",response_model=List[RoomResponse],description="Filter rooms within a specific price range (min to max).")
def search_rooms_by_price(min_price: float,max_price: float,db: Session = Depends(get_db)):
    return searchRoomsByPrice(min_price, max_price, db)

@room_router.get("/{room_id}",response_model=RoomResponse,description="Fetch a specific room's details by its unique room ID.")
def get_room_by_id(room_id: int, db: Session = Depends(get_db)):
    return getRoomById(room_id, db)

@room_router.get("/",response_model=List[RoomResponse],description="Retrieve all available rooms along with their type, price, amenities, and status.")
def get_all_rooms(db: Session = Depends(get_db)):
    return getAllRooms(db)

@room_router.put("/{room_id}",response_model=RoomResponse,description="Update an existing room's details like price, amenities, capacity, or status. Admin-only access.",dependencies=[Depends(require_scope(["admin:full"]))])
def update_room(params:RoomUpdate=Depends(),db: Session = Depends(get_db)):
    room_id=params.room_id
    room_type_id=params.room_type_id
    price=params.price
    status=params.status
    capacity=params.capacity
    details=params.details
    return updateRoom(room_id, room_type_id, price, status, capacity, details, db)

@room_router.put("/update-image/{room_id}",description="Update room image. Delete the old one and uploads a new image. Admin-only access.",dependencies=[Depends(require_scope(["admin:full"]))])
async def update_room_image(room_id: int,image: UploadFile = File(...),db: Session = Depends(get_db)):
    ext = os.path.splitext(image.filename)[1].lower()
    if ext not in {".jpg", ".jpeg", ".png"}:
        raise HTTPException(status_code=400, detail="Invalid file type. Only JPEG, JPG, PNG are allowed")
    return await updateRoomImage(room_id,image,db)

@room_router.delete("/{room_id}",description="Delete a specific room by its ID. Admin-only access.",dependencies=[Depends(require_scope(["admin:full"]))])
def delete_room(room_id: int, db: Session = Depends(get_db)):
    return deleteRoom(room_id, db)

@room_type_router.post("/create",response_model=RoomTypeResponse,description="Add a new room type. Admin-only access.",dependencies=[Depends(require_scope(["admin:full"]))])
def add_room_type(room_type: RoomTypeBase, db: Session = Depends(get_db)):
    return addRoomType(room_type, db)

@room_type_router.get("/",response_model=List[RoomTypeResponse],description="Get a list of all available room types.",dependencies=[Depends(require_scope(["admin:full"]))])
def get_all_room_types(db: Session = Depends(get_db)):
    return getAllRoomTypes(db)

@room_type_router.get("/{room_type_id}",response_model=RoomTypeResponse,description="Retrieve details of a specific room type by its ID.",dependencies=[Depends(require_scope(["admin:full"]))])
def get_room_type_by_id(room_type_id: int, db: Session = Depends(get_db)):
    return getRoomTypeById(room_type_id, db)

@room_type_router.put("/{room_type_id}",response_model=RoomTypeResponse,description="Update an existing room type's details. Admin-only access.",dependencies=[Depends(require_scope(["admin:full"]))])
def update_room_type(room_type_id: int,room_type: RoomTypeUpdate,db: Session = Depends(get_db)):
    return updateRoomType(room_type_id, room_type, db)

@room_type_router.delete("/{room_type_id}",description="Delete a specific room type by its ID. Admin-only access.",dependencies=[Depends(require_scope(["admin:full"]))])
def delete_room_type(room_type_id: int, db: Session = Depends(get_db)):
    return deleteRoomType(room_type_id, db)

@amenity_router.post("/create",response_model=AmenityResponse,description="Add a new amenity. Admin-only access.",dependencies=[Depends(require_scope(["admin:full"]))])
def create_amenity(amenity: AmenityBase, db: Session = Depends(get_db)):
    return addAmenity(amenity, db)

@amenity_router.get("/",response_model=List[AmenityResponse],description="Fetch all available amenities offered by the hotel.")
def get_all_amenity(db: Session = Depends(get_db)):
    return getAllAmenity(db)

@amenity_router.get("/{amenity_id}",response_model=AmenityResponse,description="Get details of a specific amenity by its ID.",dependencies=[Depends(require_scope(["admin:full"]))])
def get_amenity_by_id(amenity_id: int, db: Session = Depends(get_db)):
    return getAmenityById(amenity_id, db)

@amenity_router.put("/{amenity_id}",response_model=AmenityResponse,description="Update an existing amenity. Admin-only access.",dependencies=[Depends(require_scope(["admin:full"]))])
def update_amenity(amenity_id: int,amenity: AmenityUpdate,db: Session = Depends(get_db)):
    return updateAmenity(amenity_id, amenity, db)

@amenity_router.delete("/{amenity_id}",description="Delete a specific amenity by its ID. Admin-only access.",dependencies=[Depends(require_scope(["admin:full"]))])
def delete_amenity(amenity_id: int, db: Session = Depends(get_db)):
    return deleteAmenity(amenity_id, db)

@room_router.put("/{room_id}/amenity/{amenity_id}",description="Add Amenities to rooms. Accessible to admins only.",dependencies=[Depends(require_scope(["admin:full"]))])
def add_amenity_to_room(room_id:int,amenity_id:int,db:Session=Depends(get_db)):
    return addAmenityToRoom(room_id,amenity_id,db)

@room_router.delete("/{room_id}/amenity/{amenity_id}",description="Remove Amenities to rooms. Accessible to admins only.",dependencies=[Depends(require_scope(["admin:full"]))])
def remove_amenity_from_room(room_id:int,amenity_id:int,db:Session=Depends(get_db)):
    return removeAmenityFromRoom(room_id,amenity_id,db)