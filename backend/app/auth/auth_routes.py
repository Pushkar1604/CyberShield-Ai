from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.schemas.user_schema import UserCreate
from app.database.dependencies import get_db
from app.database.models import User

from app.schemas.user_schema import UserLogin
from app.auth.hash import verify_password
from app.auth.jwt_handler import create_access_token

from app.auth.dependencies import get_current_user

from app.auth.hash import hash_password

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

@router.post("/register")
def register(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    new_user = User(
        username=user.username,
        email=user.email,
        password=hash_password(
            user.password
        )
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return {
        "message": "User created",
        "user_id": new_user.id
    }



@router.post("/login")
def login(
    user: UserLogin,
    db: Session = Depends(get_db)
):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not existing_user:
        return {
            "error": "Invalid credentials"
        }

    if not verify_password(
        user.password,
        existing_user.password
    ):
        return {
            "error": "Invalid credentials"
        }

    token = create_access_token({
        "user_id": existing_user.id,
        "email": existing_user.email
    })

    return {
        "access_token": token,
        "token_type": "bearer"
    }



@router.get("/me")
def get_me(
    current_user = Depends(get_current_user)
):
    return {
        "user": current_user
    }