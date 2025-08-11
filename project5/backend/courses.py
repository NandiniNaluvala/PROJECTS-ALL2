from fastapi import APIRouter,Depends, HTTPException
from sqlalchemy.orm import Session
import database,models,schemes

router=APIRouter(tags=["Courses"])

@router.post("/",response_model=schemes.CourseCreate)
def create_course(course: schemes.CourseCreate,db:
                  Session=Depends(database.get_db)):
    new_course=models.Course(**course.dict(),
                             instructor_id=1) #Dummy
    db.add(new_course)
    db.commit()
    db.refresh(new_course)
    return new_course
@router.get("/")
def list_course(db:Session=Depends(database.get_db)):
    return db.query(models.Course).all()