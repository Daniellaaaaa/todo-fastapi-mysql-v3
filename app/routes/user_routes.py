from datetime import datetime
from fastapi import APIRouter, HTTPException, status
from app.database import db
from app.models.user import User, UpdateUser
from app import queries
import logging

logger = logging.getLogger(__name__)

router = APIRouter()

@router.get("/")
def home():
    return {
        "status": "success",
        "message": "Welcome to Todo-App"
    }

@router.post("/users", status_code=status.HTTP_201_CREATED)
def create_user(user: User):
    # logger.info("USER FROM RESPONSE:", user)
    try:
        with db.get_cursor() as cursor:
            cursor.execute(
                queries.CREATE_USER,
                (user.username, user.password, user.email)
            )

            logger.info(f"User Created successfully")

    except Exception as e:
        logger.error(f"failed to create user: {e}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail = {
                "status": "error",
                "message": f"failed to create user: {e}",
                "timestamp": f"{datetime.utcnow()}"
            }
            )
    
    return {
            "status": "success",
            "data": user,
            "timestamp": datetime.utcnow()
        }

@router.get("/users")
def get_all_users():
    try:
        with db.get_cursor() as cursor:
            cursor.execute(queries.GET_ALL_USERS)
            rows = cursor.fetchall()

        if not rows:
            return {
                "status": "success",
                "message": "No users found",
                "data": [],
                "timestamp": datetime.utcnow()
            }

        return {
            "status": "success",
            "message": "Users retrieved",
            "data": rows,
            "timestamp": datetime.utcnow()
        }

    except Exception as e:
        logger.error(f"Failed to get users: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={
                "status": "error",
                "message": f"Failed to get users: {e}",
                "timestamp": f"{datetime.utcnow()}"
            }
        )


@router.put("/users/{user_id}", status_code=status.HTTP_200_OK)
def update_user(user_id: int, data: UpdateUser):
    try:
        with db.get_cursor() as cursor:
            
            if data.username:
                cursor.execute(queries.UPDATE_USER_NAME, (data.username, user_id))
            if data.email:
                cursor.execute(queries.UPDATE_USER_EMAIL, (data.email, user_id))
            if data.password:
                cursor.execute(queries.UPDATE_USER_PASSWORD, (data.password, user_id))


            cursor.execute(queries.UPDATED_USER, (user_id,))
            updated_user = cursor.fetchone()

        if not updated_user:
            raise HTTPException(status_code=404, detail="User not found")

        return {
            "status": "success",
            "message": "User updated successfully",
            "data": updated_user,
            "timestamp": f"{datetime.utcnow()}"
        }

    except Exception as e:
        logger.error(f"Failed to update user: {e}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "status": "error",
                "message": f"Failed to update user: {e}",
                "timestamp": f"{datetime.utcnow()}"
            }
        )
    
    
@router.delete("/users/{user_id}", status_code=status.HTTP_200_OK)
def delete_user(user_id: int):
    try:
        with db.get_cursor() as cursor:
            cursor.execute(queries.GET_USER_BY_ID, (user_id,))
            user = cursor.fetchone()
            if not user:
                raise HTTPException(status_code=404, detail="User not found")

            
            cursor.execute(queries.DELETE_USER, (user_id,))
        
        return {
            "status": "success",
            "message": f"User with ID {user_id} deleted successfully",
            "timestamp": f"{datetime.utcnow()}"
        }

    except Exception as e:
        logger.error(f"Failed to delete user: {e}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "status": "error",
                "message": f"Failed to delete user: {e}",
                "timestamp": f"{datetime.utcnow()}"
            }
        )

