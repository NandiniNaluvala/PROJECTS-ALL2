from fastapi import APIRouter

router = APIRouter(tags=["Recommendations"])

@router.post("/")
def recommend_courses():
    return [
        {"id":1, "title":"Python Basis","Score":0.95},
        {"id":2, "title":"Reactmfor beginners","Score":0.90}
    ]