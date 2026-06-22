from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.shared import get_db
from users.schemas import (
    UserCreate,
    UserUpdate,
    UserResponseEnvelope,
    UserResponseList,
)
from users.service import UserService

router = APIRouter(prefix="/users", tags=["Users"])


def get_user_service(
    db: Session = Depends(get_db),
) -> UserService:
    return UserService(db)


@router.post("/", response_model=UserResponseEnvelope)
def create_user(
    data: UserCreate,
    service: UserService = Depends(get_user_service),
):
    user = service.create_user(data)

    return {
        "success": True,
        "message": "User created successfully",
        "data": user,
    }


@router.get("/", response_model=UserResponseList)
def get_users(
    limit: int = Query(100, ge=1, le=1000),
    service: UserService = Depends(get_user_service),
):
    users = service.get_users(limit)

    return {
        "success": True,
        "message": "Users fetched successfully",
        "count": len(users),
        "data": users,
    }


@router.get("/admin", response_model=UserResponseList)
def get_admin_users(
    limit: int = Query(100, ge=1, le=1000),
    service: UserService = Depends(get_user_service),
):
    users = service.get_admin_users(limit)

    return {
        "success": True,
        "message": "Admin users fetched successfully",
        "count": len(users),
        "data": users,
    }


@router.get("/active", response_model=UserResponseList)
def get_active_users(
    limit: int = Query(100, ge=1, le=1000),
    service: UserService = Depends(get_user_service),
):
    users = service.get_active_users(limit)

    return {
        "success": True,
        "message": "Active users fetched successfully",
        "count": len(users),
        "data": users,
    }


@router.get("/{user_id}", response_model=UserResponseEnvelope)
def get_user(
    user_id: str,
    service: UserService = Depends(get_user_service),
):
    user = service.get_user_by_id(user_id)

    return {
        "success": True,
        "message": "User fetched successfully",
        "data": user,
    }


@router.put("/{user_id}", response_model=UserResponseEnvelope)
def update_user(
    user_id: str,
    data: UserUpdate,
    service: UserService = Depends(get_user_service),
):
    user = service.update_user(user_id, data)

    return {
        "success": True,
        "message": "User updated successfully",
        "data": user,
    }


@router.delete("/{user_id}", response_model=UserResponseEnvelope)
def delete_user(
    user_id: str,
    service: UserService = Depends(get_user_service),
):
    user = service.delete_user(user_id)

    return {
        "success": True,
        "message": "User deleted successfully",
        "data": user,
    }