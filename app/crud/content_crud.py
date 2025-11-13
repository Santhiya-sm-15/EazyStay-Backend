from datetime import datetime
from bson import ObjectId
from fastapi import HTTPException, UploadFile
from app.models.content_model import About, AboutUpdate, CancellationPolicy, CancellationPolicyUpdate, Contact, ContactUpdate, Facility, Gallery, Home, HomeUpdate, Social_Media, Social_Media_Update, TermsAndCondition, TermsAndConditionUpdate
from app.core.database import home_collection, about_collection, gallery_collection, facility_collection, contact_collection, terms_and_conditions_collection, cancellation_policies_collection
from app.core.utils import helper
from app.utils.github_storage import github_storage
from app.utils.helpers import upload_image_to_github

async def addHome(home:Home):
    # Upload image to GitHub
    background_image_url = await upload_image_to_github(home.background_image, folder="home", filename=home.background_image.filename)
    logo_image_url = await upload_image_to_github(home.logo_image, folder="home", filename=home.logo_image.filename)

    if not background_image_url or not logo_image_url:
        raise HTTPException(status_code=500,detail="Image upload failed")
    
    data = home.model_dump(exclude={"background_image","logo_image"})
    data["background_image_url"] = background_image_url
    data["logo_image_url"] = logo_image_url
    data["created_at"]=datetime.utcnow()
    data["updated_at"]=datetime.utcnow()

    home_data = await home_collection.insert_one(data)
    home_data = await home_collection.find_one({"_id":home_data.inserted_id})
    return helper(home_data)

async def updateHome(id:str,home:HomeUpdate):
    data=home.model_dump(exclude_unset=True)
    data["updated_at"]=datetime.utcnow()
    result=await home_collection.update_one({"_id": ObjectId(id)}, {"$set": data})
    if result.matched_count==0:
        raise HTTPException(status_code=404,detail="Home content not found")
    home_data = await home_collection.find_one({"_id":ObjectId(id)})
    return helper(home_data)

async def updateHomeImage(id:str,choice:str,image:UploadFile):
    home_data = await home_collection.find_one({"_id":ObjectId(id)})
    if not home_data:
        raise HTTPException(status_code=404,detail="Home content not found")
    if choice=="Logo":
        old_image_url = home_data["logo_image_url"]
    else:
        old_image_url = home_data["background_image_url"]

    content = await image.read()
    new_image_url = github_storage.update_image(
        old_file_path=old_image_url,
        new_file_content=content,
        new_file_name=image.filename,
        folder="home"
    )
    if not new_image_url:
        raise HTTPException(status_code=500,detail="Home image upload failed")
    if choice=="Logo":
        data={"logo_image_url":new_image_url}
    else:
        data={"background_image_url":new_image_url}
    data["updated_at"]=datetime.utcnow()
    result=await home_collection.update_one({"_id": ObjectId(id)}, {"$set": data})
    home_data = await home_collection.find_one({"_id":ObjectId(id)})
    return helper(home_data)

async def retrieveHome():
    home = await home_collection.find_one()
    if not home:
        raise HTTPException(status_code=404,detail="Home content not found")
    return helper(home)

async def addAbout(about:About):
    data=about.model_dump()
    data["created_at"]=datetime.utcnow()
    data["updated_at"]=datetime.utcnow()
    about_data = await about_collection.insert_one(data)
    about_data = await about_collection.find_one({"_id":about_data.inserted_id})
    return helper(about_data)

async def updateAbout(id:str,about:AboutUpdate):
    data=about.model_dump(exclude_unset=True)
    data["updated_at"]=datetime.utcnow()
    result=await about_collection.update_one({"_id": ObjectId(id)}, {"$set": data })
    if result.matched_count==0:
        raise HTTPException(status_code=404,detail="About content not found")
    about_data = await about_collection.find_one({"_id":ObjectId(id)})
    return helper(about_data)

async def retrieveAbout():
    about = []
    async for a in about_collection.find():
        about.append(helper(a))
    if not about:
        raise HTTPException(status_code=404,detail="About content not found")
    return about

async def addGallery(gallery:Gallery):
    # Upload image to GitHub
    image_url = await upload_image_to_github(gallery.image, folder="gallery", filename=gallery.image.filename)

    if not image_url:
        raise HTTPException(status_code=500,detail="Image upload failed")
    data = gallery.model_dump(exclude={"image"})
    data["image_url"] = image_url
    data["created_at"]=datetime.utcnow()
    data["updated_at"]=datetime.utcnow()

    gallery_data = await gallery_collection.insert_one(data)
    gallery_data = await gallery_collection.find_one({"_id":gallery_data.inserted_id})
    return helper(gallery_data)

async def updateGallery(id:str,image:UploadFile):
    gallery_data = await gallery_collection.find_one({"_id":ObjectId(id)})
    if not gallery_data:
        raise HTTPException(status_code=404,detail="Gallery content not found")
    old_image_url = gallery_data["image_url"]

    content = await image.read()
    new_image_url = github_storage.update_image(
        old_file_path=old_image_url,
        new_file_content=content,
        new_file_name=image.filename,
        folder="gallery"
    )
    if not new_image_url:
        raise HTTPException(status_code=500,detail="Gallery image upload failed")
    result=await gallery_collection.update_one({"_id": ObjectId(id)}, {"$set": {"image_url":new_image_url,"updated_at":datetime.utcnow()}})
    gallery_data = await gallery_collection.find_one({"_id":ObjectId(id)})
    return helper(gallery_data)

async def retrieveGallery():
    gallery = []
    async for g in gallery_collection.find():
        gallery.append(helper(g))
    if not gallery:
        raise HTTPException(status_code=404,detail="Gallery content not found")
    return gallery

async def addFacility(facility:Facility):
    # Upload image to GitHub
    image_url = await upload_image_to_github(facility.image, folder="facility", filename=facility.image.filename)

    if not image_url:
        raise HTTPException(status_code=500,detail="Image upload failed")
    data = facility.model_dump(exclude={"image"})
    data["image_url"] = image_url
    data["created_at"]=datetime.utcnow()
    data["updated_at"]=datetime.utcnow()

    facility_data = await facility_collection.insert_one(data)
    facility_data = await facility_collection.find_one({"_id":facility_data.inserted_id})
    return helper(facility_data)

async def updateFacility(id:str,image:UploadFile):
    facility_data = await facility_collection.find_one({"_id":ObjectId(id)})
    if not facility_data:
        raise HTTPException(status_code=404,detail="Facility content not found")
    old_image_url = facility_data["image_url"]
    
    content = await image.read()
    new_image_url = github_storage.update_image(
        old_file_path=old_image_url,
        new_file_content=content,
        new_file_name=image.filename,
        folder="facility"
    )
    if not new_image_url:
        raise HTTPException(status_code=500,detail="Facility image upload failed")
    result=await facility_collection.update_one({"_id": ObjectId(id)}, {"$set": {"image_url":new_image_url,"updated_at":datetime.utcnow()}})
    facility_data = await facility_collection.find_one({"_id":ObjectId(id)})
    return helper(facility_data)

async def retrieveFacility():
    facility = []
    async for f in facility_collection.find():
        facility.append(helper(f))
    if not facility:
        raise HTTPException(status_code=404,detail="Facility content not found")
    return facility

async def addContact(contact:Contact):
    data=contact.model_dump()
    data["created_at"]=datetime.utcnow()
    data["updated_at"]=datetime.utcnow()
    contact_data = await contact_collection.insert_one(data)
    contact_data = await contact_collection.find_one({"_id":contact_data.inserted_id})
    return helper(contact_data)

async def updateContact(id:str,contact:ContactUpdate):
    data=contact.model_dump(exclude_unset=True)
    data["created_at"]=datetime.utcnow()
    data["updated_at"]=datetime.utcnow()
    result = await contact_collection.update_one({"_id": ObjectId(id)}, {"$set": data})
    if result.matched_count==0:
        raise HTTPException(status_code=404,detail="Contact content not found")
    contact_data = await contact_collection.find_one({"_id":ObjectId(id)})
    return helper(contact_data)

async def retrieveContact():
    contact = await contact_collection.find_one()
    if not contact:
        raise HTTPException(status_code=404,detail="Contact content not found")
    return helper(contact)

async def addSocialMediaLink(id: str, data: Social_Media):
    icon_url = await upload_image_to_github(data.icon, folder="social_media", filename=data.icon.filename)
    if not icon_url:
        raise HTTPException(status_code=500, detail="Icon upload failed")

    social_media_data = data.model_dump(exclude={"icon"})
    social_media_data["icon_url"] = icon_url

    res = await contact_collection.update_one(
        {"_id": ObjectId(id)},
        {"$push": {"social_media_links": social_media_data},
        "$set": {"updated_at":datetime.utcnow()}}
    )
    if res.matched_count == 0:
        raise HTTPException(status_code=404, detail="Contact not found")

    contact_data = await contact_collection.find_one({"_id": ObjectId(id)})
    return helper(contact_data)

async def removeSocialMediaLink(id: str, name: str):
    res = await contact_collection.update_one({"_id": ObjectId(id)},{"$pull": {"social_media_links": {"name": name}}},{"$set": {"updated_at":datetime.utcnow()}})
    if res.matched_count == 0 or res.modified_count==0:
        raise HTTPException(status_code=404, detail="Social media not found")
    contact_data = await contact_collection.find_one({"_id": ObjectId(id)})
    return helper(contact_data)

async def updateSocialMediaLink(id: str, name: str, updated_fields: Social_Media_Update):
    updated_fields = updated_fields.model_dump(exclude_unset=True)
    res = await contact_collection.update_one({"_id": ObjectId(id), "social_media_links.name": name},
        {"$set": {**{f"social_media_links.$.{k}": v for k, v in updated_fields.items()},"updated_at":datetime.utcnow()}})
    if res.matched_count == 0:
        raise HTTPException(status_code=404, detail="Social media not found")
    contact_data = await contact_collection.find_one({"_id": ObjectId(id)})
    return helper(contact_data)

async def addTermsAndConditions(term:TermsAndCondition):
    data=term.model_dump(exclude_unset=True)
    data["created_at"]=datetime.utcnow()
    data["updated_at"]=datetime.utcnow()
    result = await terms_and_conditions_collection.insert_one(data)
    data = await terms_and_conditions_collection.find_one({"_id":ObjectId(result.inserted_id)})
    return helper(data)

async def updateTermsAndConditions(id:str,term:TermsAndConditionUpdate):
    data={}
    if term.term is not None:
        data["term"]=term.term
    if term.condition is not None:
        data["condition"]=term.condition
    data["updated_at"]=datetime.utcnow()
    result=await terms_and_conditions_collection.update_one({"_id":ObjectId(id)},{"$set":data})
    if result.matched_count==0:
        raise HTTPException(status_code=404,detail="Terms and conditions not found")
    updated_data=await terms_and_conditions_collection.find_one({"_id":ObjectId(id)})
    return helper(updated_data)

async def removeTermsAndConditions(id:str):
    result=await terms_and_conditions_collection.find_one({"_id":ObjectId(id)})
    if not result:
        raise HTTPException(status_code=404,detail="Terms and conditions not found")
    await terms_and_conditions_collection.delete_one({"_id":ObjectId(id)})
    return {"message":f"Terms and condition with {id} removed successfully"}

async def getTermsAndConditions():
    result=[]
    async for data in terms_and_conditions_collection.find():
        result.append(helper(data))
    if not result:
        raise HTTPException(status_code=404,detail="Terms and conditions not found")
    return result

async def addCancellationPolicy(policy:CancellationPolicy):
    data=policy.model_dump(exclude_unset=True)
    data["created_at"]=datetime.utcnow()
    data["updated_at"]=datetime.utcnow()
    result = await cancellation_policies_collection.insert_one(data)
    data = await cancellation_policies_collection.find_one({"_id":ObjectId(result.inserted_id)})
    return helper(data)

async def updateCancellationPolicy(id:str,policy:CancellationPolicyUpdate):
    data={}
    if policy.days_before is not None:
        data["days_before"]=int(policy.days_before)
    if policy.percentage is not None:
        data["percentage"]=float(policy.percentage)
    data["updated_at"]=datetime.utcnow()
    result=await cancellation_policies_collection.update_one({"_id":ObjectId(id)},{"$set":data})
    if result.matched_count==0:
        raise HTTPException(status_code=404,detail="Cancellation policies not found")
    updated_data=await cancellation_policies_collection.find_one({"_id":ObjectId(id)})
    return helper(updated_data)

async def getCancellationPolicies():
    result=[]
    async for data in cancellation_policies_collection.find():
        result.append(helper(data))
    if not result:
        raise HTTPException(status_code=404,detail="Cancellation policies not found")
    return result