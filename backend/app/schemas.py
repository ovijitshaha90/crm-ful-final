from ctypes import Array
from pydantic import BaseModel, EmailStr
from typing import Optional, Any, List

class UserCreate(BaseModel):
    first_name: str
    last_name: str
    email: str
    password: Optional[str] = None
    permissions: Optional[str] = None
    activated: Optional[bool] = None
    superuser: Optional[int] = None
    admin: Optional[int] = None
    group: Optional[List[int]] = None
    
class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    email: str
    class Config:
        orm_mode = True

class PostBase(BaseModel):
    title: str
    content: str
    cat: int


class PostCreate(PostBase):
    pass

class PostUpdate(PostBase):
    pass

class PostOut(BaseModel):
    id: int
    title: str
    content: str
    slug: str
    user_id: int

    class Config:
        orm_mode = True


class Category(BaseModel):
    name: str
    description: str

class CategoryCreate(Category):
    pass

class CategoryUpdate(Category):
    pass



class PostPostcategory(BaseModel):
    post_id: int
    postcategory_id: int

class Districts(BaseModel):
    name: str
    division: str

class Thanas(BaseModel):
    name: str
    district_id: int

class Referrals(BaseModel):
    name: str
    address: str
    district_id: int
    thana_id: int
    district_name: Optional[str] = None
    thana_name: Optional[str] = None

class Users(BaseModel):
    email: EmailStr
    password: str
    activated: int
    permissions: Optional[str] = None
    activation_code: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None

class Group(BaseModel):
    name: str
    permissions: Any

class Camps(BaseModel):
    name: str
    district_id: int

class Callerinfo(BaseModel):
    caller_id: str
    telephone: Optional[str] = None
    name: Optional[str] = None
    age: Optional[int] = None
    age_category: Optional[str] = None
    called_helpline_before: Optional[str] = None
    district: Optional[str] = None
    thana: Optional[str] = None
    sex: Optional[str] = None
    medication: Optional[str] = None
    medication_details: Optional[str] = None
    therapeutics_service: Optional[str] = None
    therapeutics_service_details: Optional[str] = None
    problem_description: Optional[str] = None
    symptom: Optional[str] = None
    action_taken: Optional[str] = None
    risk_assessment: Optional[str] = None
    risk_assessment_o: Optional[str] = None
    issue_of_counseling: Optional[str] = None
    reffred_service: Optional[str] = None
    reason_for_reffred: Optional[str] = None
    service_center_name: Optional[str] = None
    service_center_address: Optional[str] = None
    call_duration: Optional[str] = None
    marital_status: Optional[str] = None
    counseling_service_rating: Optional[str] = None
    how_did_you_hear: Optional[str] = None
    call_types: Optional[str] = None
    data_inputted_by : Optional[str] = None
    data_verified_by : Optional[str] = None
    data_verified_date : Optional[str] = None
    data_verified_date : Optional[str] = None
    camp : Optional[str] = None
    user_id : Optional[int] = None
    nationality : Optional[str] = None


class PostPostcategoryOut(PostPostcategory):
    post_id: int
    postcategory_id: int
    class Config:
        orm_mode = True