from fastapi import APIRouter,Depends, HTTPException
from sqlalchemy.orm import session
import database,models,schemes,utils

router=APIRouter(tags=["auth"])

@router.post("/register",response_model=schemes.UserOut)
def register(user:schemes.UserCreate,db:
             session=Depends(database.get_db)):
    if db.query(models.User).filter(models.User.email==user.email).first():
        raise HTTPException(status_code=400,details="Email already exists")
        hashed_pwd=utils.hash_password(user.password)
        new_user=models.User(name=user.name,email=user.email,
                             password_hash=hashed_pwd,role=user.role)
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
    
@router.post("/login",response_model=schemes.Token)
def login(user:schemes.UserCreate,
          db: session=Depends(database.get_db)):
    db_user=db.query(models.User).filter(models.Use.email==user.email).first()
    if not db_user or not utils.verify_password(user.password,db_user.password_hash):
        raise HTTPException(status_code=401,detail="Invalid credentials")
    token=utils.create_access_token({"sub":db_user.email,
                                     "role":db_user.role})
    return{"access_token":token,"token_type":"bearer"}