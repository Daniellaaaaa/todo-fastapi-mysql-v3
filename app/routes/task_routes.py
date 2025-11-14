from fastapi import APIRouter, HTTPException, status
from datetime import datetime
from app.database import db
from app.models.task import Task, TaskResponse, UpdateTaskTitle
from app import queries
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task(task: Task):
    try:
       
        with db.get_cursor() as cursor:
            cursor.execute(
                queries.CREATE_TASK,
                (task.title, task.user_id)
            )
            
            logger.info(f"Task created successfully with ID")


        return {
            "status": "success",
            "message": "Task created successfully",
            "data": {
                "title": task.title,
                "user_id": task.user_id
            },
            "timestamp": datetime.utcnow()
        }

    except Exception as e:
        logger.error(f"Failed to create task: {e}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "status": "error",
                "message": f"Failed to create task: {e}",
                "timestamp": f"{datetime.utcnow()}"
            }
        )
    
@router.get("/tasks", status_code=status.HTTP_200_OK)
def get_all_tasks():
    try:
        with db.get_cursor() as cursor:
            cursor.execute(queries.GET_ALL_TASKS)
            tasks = cursor.fetchall() 

        return {
            "status": "success",
            "message": "All tasks retrieved successfully",
            "data": tasks, 
            "timestamp": datetime.utcnow()
        }

    except Exception as e:
        logger.error(f"Failed to fetch tasks: {e}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "status": "error",
                "message": f"Failed to fetch tasks: {e}",
                "timestamp": f"{datetime.utcnow()}"
            }
        )

@router.put("/tasks/{task_id}", status_code=status.HTTP_200_OK)
def update_task(task_id: int, data: UpdateTaskTitle):
    try:
        with db.get_cursor() as cursor:
            cursor.execute(queries.UPDATE_TASK_TITLE, (data.title, task_id))

            cursor.execute(queries.GET_TASK_BY_ID, (task_id,))
            updated_task = cursor.fetchone()

        if not updated_task:
            raise HTTPException(status_code=404, detail="Task not found")

        return {
            "status": "success",
            "message": "Task updated successfully",
            "data": updated_task,
            "timestamp": f"{datetime.utcnow()}"
        }

    except Exception as e:
        logger.error(f"Failed to update task: {e}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "status": "error",
                "message": f"Failed to update task: {e}",
                "timestamp": f"{datetime.utcnow()}"
            }
        )
    
@router.delete("/tasks/{task_id}", status_code=status.HTTP_200_OK)
def delete_task(task_id: int):
    try:
        with db.get_cursor() as cursor:
            cursor.execute(queries.GET_TASK_BY_ID, (task_id,))
            task = cursor.fetchone()
            if not task:
                raise HTTPException(status_code=404, detail="Task not found")

            cursor.execute(queries.DELETE_TASK, (task_id,))
        
        return {
            "status": "success",
            "message": f"Task with ID {task_id} deleted successfully",
            "timestamp": f"{datetime.utcnow()}"
        }

    except Exception as e:
        logger.error(f"Failed to delete task: {e}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "status": "error",
                "message": f"Failed to delete task: {e}",
                "timestamp": f"{datetime.utcnow()}"
            }
        )
