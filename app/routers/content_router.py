from typing import List, Literal
from fastapi import APIRouter, Depends, UploadFile
from app.auth.jwt_handler import require_scope
from app.crud.content_crud import addAbout, addCancellationPolicy, addContact, addFacility, addGallery, addHome, addSocialMediaLink, addTermsAndConditions, getCancellationPolicies, getTermsAndConditions, removeSocialMediaLink, removeTermsAndConditions, retrieveAbout, retrieveContact, retrieveFacility, retrieveGallery, retrieveHome, updateAbout, updateCancellationPolicy, updateContact, updateFacility, updateGallery, updateHome, updateHomeImage, updateSocialMediaLink, updateTermsAndConditions
from app.models.content_model import About, AboutResponse, AboutUpdate, CancellationPolicy, CancellationPolicyResponse, CancellationPolicyUpdate, Contact, ContactResponse, ContactUpdate, Facility, FacilityResponse, Gallery, GalleryResponse, Home, HomeResponse, HomeUpdate, Social_Media, Social_Media_Update, TermsAndCondition, TermsAndConditionResponse, TermsAndConditionUpdate

content_router=APIRouter(prefix="/content",tags=["Content"])

@content_router.post("/home",description="Add Home content. Accessible only by admin.",response_model=HomeResponse,dependencies=[Depends(require_scope(["admin:full"]))])
async def add_home(home:Home=Depends()):
    return await addHome(home)

@content_router.put("/home/{id}",description="Update home content. Accessible only by admin.",response_model=HomeResponse,dependencies=[Depends(require_scope(["admin:full"]))])
async def update_home(id:str,home:HomeUpdate):
    return await updateHome(id,home)

@content_router.put("/home/{id}/image",description="Update Home background image or Logo image. Accessible only by admin.",response_model=HomeResponse,dependencies=[Depends(require_scope(["admin:full"]))])
async def update_home_image(id:str,choice:Literal["Logo","Background"],image:UploadFile):
    return await updateHomeImage(id,choice,image)

@content_router.get("/home",description="Get home content. Accessible only by admin.",response_model=HomeResponse,dependencies=[Depends(require_scope(["admin:full"]))])
async def retrieve_home():
    return await retrieveHome()

@content_router.post("/about",description="Add about content. Accessible only by admin.",response_model=AboutResponse,dependencies=[Depends(require_scope(["admin:full"]))])
async def add_about(about:About=Depends()):
    return await addAbout(about)

@content_router.put("/about/{id}",description="Update about content. Accessible only by admin.",response_model=AboutResponse,dependencies=[Depends(require_scope(["admin:full"]))])
async def update_about(id:str,about:AboutUpdate):
    return await updateAbout(id,about)

@content_router.get("/about",description="Get about content. Accessible only by admin.",response_model=List[AboutResponse],dependencies=[Depends(require_scope(["admin:full"]))])
async def retrieve_about():
    return await retrieveAbout()

@content_router.post("/gallery",description="Add gallery content. Accessible only by admin.",response_model=GalleryResponse,dependencies=[Depends(require_scope(["admin:full"]))])
async def add_gallery(gallery:Gallery=Depends()):
    return await addGallery(gallery)

@content_router.put("/gallery/{id}",description="Update gallery content. Accessible only by admin.",response_model=GalleryResponse,dependencies=[Depends(require_scope(["admin:full"]))])
async def update_gallery(id:str,image:UploadFile):
    return await updateGallery(id,image)

@content_router.get("/gallery",description="Get gallery content. Accessible only by admin.",response_model=List[GalleryResponse],dependencies=[Depends(require_scope(["admin:full"]))])
async def retrieve_gallery():
    return await retrieveGallery()

@content_router.post("/facility",description="Add facility content. Accessible only by admin.",response_model=FacilityResponse,dependencies=[Depends(require_scope(["admin:full"]))])
async def add_facility(facility:Facility=Depends()):
    return await addFacility(facility)

@content_router.put("/facility/{id}",description="Update facility content. Accessible only by admin.",response_model=FacilityResponse,dependencies=[Depends(require_scope(["admin:full"]))])
async def update_facility(id:str,image:UploadFile):
    return await updateFacility(id,image)

@content_router.get("/facility",description="Get facility content. Accessible only by admin.",response_model=List[FacilityResponse],dependencies=[Depends(require_scope(["admin:full"]))])
async def retrieve_facility():
    return await retrieveFacility()

@content_router.post("/contact",description="Add contact content. Accessible only by admin.",response_model=ContactResponse,dependencies=[Depends(require_scope(["admin:full"]))])
async def add_contact(contact:Contact=Depends()):
    return await addContact(contact)

@content_router.put("/contact/{id}",description="Update contact content. Accessible only by admin.",response_model=ContactResponse,dependencies=[Depends(require_scope(["admin:full"]))])
async def update_contact(id:str,contact:ContactUpdate):
    return await updateContact(id,contact)

@content_router.get("/contact",description="Get contact content. Accessible only by admin.",response_model=ContactResponse,dependencies=[Depends(require_scope(["admin:full"]))])
async def retrieve_contact():
    return await retrieveContact() 

@content_router.put("/contact/{id}/add-social-media-links/",description="Add Social Media Links to Contact. Accessible only by admin.",response_model=ContactResponse,dependencies=[Depends(require_scope(["admin:full"]))])
async def add_social_media_link(id:str,data:Social_Media=Depends()):
    return await addSocialMediaLink(id,data)

@content_router.put("/contact/{id}/remove-social-media-links/",description="Remove Social Media Links from Contact. Accessible only by admin.",response_model=ContactResponse,dependencies=[Depends(require_scope(["admin:full"]))])
async def remove_social_media_link(id:str,name:str):
    return await removeSocialMediaLink(id,name)

@content_router.put("/contact/{id}/update-social-media-links/",description="Update Social Media Links in Contact. Accessible only by admin.",response_model=ContactResponse,dependencies=[Depends(require_scope(["admin:full"]))])
async def update_social_media_link(id: str, name: str, updated_fields: Social_Media_Update=Depends()):
    return await updateSocialMediaLink(id,name,updated_fields)

@content_router.post("/terms-and-conditons",description="Add terms and conditions. Accessible only by admin.",response_model=TermsAndConditionResponse,dependencies=[Depends(require_scope(["admin:full"]))])
async def add_terms_and_conditions(term:TermsAndCondition=Depends()):
    return await addTermsAndConditions(term)

@content_router.put("/terms-and-conditons/{id}",description="Update terms and conditions. Accessible only by admin.",response_model=TermsAndConditionResponse,dependencies=[Depends(require_scope(["admin:full"]))])
async def update_terms_and_conditions(id:str,term:TermsAndConditionUpdate=Depends()):
    return await updateTermsAndConditions(id,term)

@content_router.delete("/terms-and-conditions/{id}",description="Remove terms and conditions. Accessible only by admin.",dependencies=[Depends(require_scope(["admin:full"]))])
async def remove_terms_and_conditions(id:str):
    return await removeTermsAndConditions(id)

@content_router.get("/terms-and-conditions/",description="Get all terms and conditions. Anyone can view it",response_model=List[TermsAndConditionResponse])
async def get_terms_and_conditions():
    return await getTermsAndConditions()

@content_router.post("/cancellation-policy",description="Add cancellation policy. Accessible only by admin.",response_model=CancellationPolicyResponse,dependencies=[Depends(require_scope(["admin:full"]))])
async def add_cancellation_policy(policy:CancellationPolicy=Depends()):
    return await addCancellationPolicy(policy)

@content_router.put("/cancellation-policy/{id}",description="Update cancellation policy. Accessible only by admin.",response_model=CancellationPolicyResponse,dependencies=[Depends(require_scope(["admin:full"]))])
async def update_cancellation_policy(id:str,policy:CancellationPolicyUpdate=Depends()):
    return await updateCancellationPolicy(id,policy)

@content_router.get("/cancellation-policiy/",description="Get all cancellation policies. Anyone can view it",response_model=List[CancellationPolicyResponse])
async def get_cancellation_policies():
    return await getCancellationPolicies()