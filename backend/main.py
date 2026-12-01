from datetime import datetime
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from database import engine, SessionLocal, Base, get_db
from models import Task

Base.metadata.create_all(bind=engine)

app = FastAPI(title="TaskBoard API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    description: str = Field(..., min_length=1, max_length=300)
    assignee: str = Field(..., min_length=1, max_length=100)
    due_date: str = Field(..., min_length=1, max_length=20)


def seed_tasks():
    db = SessionLocal()
    try:
        if db.query(Task).count() == 0:
            initial_tasks = [
                Task(
                    title="Задача 1: Сверстать главный экран",
                    description="Краткое описание блока с двумя строчками для планера задач.",
                    assignee="Шумкова Татьяна",
                    due_date="17.02.25",
                    status="active",
                ),
                Task(
                    title="Задача 2: Настроить API на FastAPI",
                    description="Реализовать сохранение и получение задач из базы данных SQLite.",
                    assignee="Шумкова Татьяна",
                    due_date="18.02.25",
                    status="active",
                ),
                Task(
                    title="Задача 3: Прототип в Figma",
                    description="Собрать экраны Main, Profile и форму добавления новой задачи.",
                    assignee="Шумкова Татьяна",
                    due_date="15.02.25",
                    completed_date="17.02.25",
                    status="completed",
                ),
            ]
            db.add_all(initial_tasks)
            db.commit()
    finally:
        db.close()


seed_tasks()


@app.get("/tasks")
def get_tasks(status_filter: str | None = None, db: Session = Depends(get_db)):
    query = db.query(Task)
    if status_filter:
        query = query.filter(Task.status == status_filter)
    return query.all()


@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task(task_data: TaskCreate, db: Session = Depends(get_db)):
    new_task = Task(
        title=task_data.title.strip(),
        description=task_data.description.strip(),
        assignee=task_data.assignee.strip(),
        due_date=task_data.due_date.strip(),
        status="active",
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task


@app.patch("/tasks/{task_id}/complete")
def complete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Задача не найдена")

    task.status = "completed"
    task.completed_date = datetime.now().strftime("%d.%m.%y")
    db.commit()
    db.refresh(task)
    return task
