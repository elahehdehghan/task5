from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional

#  مدل Book با Pydantic
class Book(BaseModel):
    title: str = Field(..., min_length=3, max_length=100, description="عنوان کتاب")
    author: str = Field(..., min_length=1, description="نویسنده")
    publisher: str = Field(..., min_length=1, description="ناشر")
    year: int = Field(..., ge=1900, le=2030, description="سال انتشار")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

books: List[Book] = [
    Book(title="Learn Python", author="John Doe", publisher="Tech Press", year=2020),
    Book(title="Python for Beginners", author="Jane Smith", publisher="Code Books", year=2021),
    Book(title="Advanced Python", author="John Doe", publisher="Tech Press", year=2022),
    Book(title="JavaScript Essentials", author="Mike Lee", publisher="Web Pub", year=2019)
]


@app.get("/")
async def root():
    return "Hello World!"

# سلام شخصی‌سازی شده
@app.get("/hello/{name}")
async def hello_name(name: str):
    return f"Hello {name}!"

# جستجوی کتاب با اعتبارسنجی و صفحه‌بندی
@app.get("/search/")
async def search_books(
    q: str = Query(..., min_length=3, max_length=100, description="کلمه کلیدی برای جستجو"),
    skip: int = Query(0, ge=0, description="تعداد مواردی که نادیده گرفته شوند"),
    limit: int = Query(10, ge=1, le=100, description="حداکثر تعداد نتایج")
):
    # فیلتر کردن بر اساس اسم، نویسنده یا ناشر
    q_lower = q.lower()
    filtered = [
        book for book in books
        if q_lower in book.title.lower()
        or q_lower in book.author.lower()
        or q_lower in book.publisher.lower()
    ]
    # اعمال صفحه‌بندی
    paginated = filtered[skip: skip + limit]
    return paginated

# اندپوینت POST برای اضافه کردن کتاب 
@app.post("/books/", response_model=Book)
async def add_book(book: Book):
    books.append(book)
    return book

@app.get("/books/")
async def get_all_books():
    return books