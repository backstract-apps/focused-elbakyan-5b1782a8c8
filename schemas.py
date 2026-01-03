from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: int
    bio: Optional[str]=None
    age: Optional[int]=None
    location_coords: Optional[str]=None
    is_verified: Optional[int]=None
    preference_distance: Optional[int]=None


class ReadProfiles(BaseModel):
    user_id: int
    bio: Optional[str]=None
    age: Optional[int]=None
    location_coords: Optional[str]=None
    is_verified: Optional[int]=None
    preference_distance: Optional[int]=None
    class Config:
        from_attributes = True


class Swipes(BaseModel):
    swiper_id: int
    swiped_id: int
    action_type: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadSwipes(BaseModel):
    swiper_id: int
    swiped_id: int
    action_type: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Matches(BaseModel):
    user1_id: Optional[int]=None
    user2_id: Optional[int]=None
    matched_at_dt: Optional[Any]=None
    is_active: Optional[int]=None


class ReadMatches(BaseModel):
    user1_id: Optional[int]=None
    user2_id: Optional[int]=None
    matched_at_dt: Optional[Any]=None
    is_active: Optional[int]=None
    class Config:
        from_attributes = True


class Messages(BaseModel):
    match_id: Optional[int]=None
    sender_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMessages(BaseModel):
    match_id: Optional[int]=None
    sender_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PutMatchesId(BaseModel):
    id: int = Field(...)
    user1_id: Optional[int]=None
    user2_id: Optional[int]=None
    matched_at_dt: Optional[str]=None
    is_active: Optional[int]=None

    class Config:
        from_attributes = True



class PutMessagesId(BaseModel):
    id: int = Field(...)
    match_id: Optional[int]=None
    sender_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: int = Field(...)
    bio: Optional[str]=None
    age: Optional[int]=None
    location_coords: Optional[str]=None
    is_verified: Optional[int]=None
    preference_distance: Optional[int]=None

    class Config:
        from_attributes = True



class PutProfilesUserId(BaseModel):
    user_id: int = Field(...)
    bio: Optional[str]=None
    age: Optional[int]=None
    location_coords: Optional[str]=None
    is_verified: Optional[int]=None
    preference_distance: Optional[int]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMessages(BaseModel):
    match_id: Optional[int]=None
    sender_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSwipesSwiperId(BaseModel):
    swiper_id: int = Field(...)
    swiped_id: int = Field(...)
    action_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSwipes(BaseModel):
    swiper_id: int = Field(...)
    swiped_id: int = Field(...)
    action_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMatches(BaseModel):
    user1_id: Optional[int]=None
    user2_id: Optional[int]=None
    matched_at_dt: Optional[str]=None
    is_active: Optional[int]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetMatchesIdQueryParams(BaseModel):
    """Query parameter validation for get_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMatchesIdQueryParams(BaseModel):
    """Query parameter validation for delete_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesUserIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteSwipesSwiperIdQueryParams(BaseModel):
    """Query parameter validation for delete_swipes_swiper_id"""
    swiper_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetSwipesSwiperIdQueryParams(BaseModel):
    """Query parameter validation for get_swipes_swiper_id"""
    swiper_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True
