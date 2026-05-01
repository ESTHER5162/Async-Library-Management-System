import asyncio
from dataclasses import dataclass
from typing import Dict, List, Optional
from datetime import datetime, timedelta

# ──────────────────────────────────────────────
# Models
# ──────────────────────────────────────────────
@dataclass
class Book:
    id: int
    title: str
    author: str
    category: str
    available: bool = True


@dataclass
class BorrowRecord:
    user: str
    book_id: int
    due_date: datetime



# Data Storage#

books: Dict[int, Book] = {
    1: Book(1, "Python Basics", "John Doe", "Programming"),
    2: Book(2, "Biology 101", "Jane Smith", "Science"),
}

borrowed: Dict[int, BorrowRecord] = {}

lock = asyncio.Lock()

FINE_PER_DAY: int = 2



# Endpoints (Simulated)#

async def search_books(
    title: Optional[str] = None,
    author: Optional[str] = None,
    category: Optional[str] = None
) -> List[Book]:
    await asyncio.sleep(0.5)

    results: List[Book] = []
    for book in books.values():
        if title and title.lower() not in book.title.lower():
            continue
        if author and author.lower() not in book.author.lower():
            continue
        if category and category.lower() not in book.category.lower():
            continue
        results.append(book)

    return results


async def borrow_book(user: str, book_id: int) -> str:
    async with lock:
        book: Optional[Book] = books.get(book_id)

        if not book:
            return "Book not found"

        if not book.available:
            return "Book already borrowed"

        await asyncio.sleep(1)

        due_date = datetime.now() + timedelta(days=7)
        book.available = False
        borrowed[book_id] = BorrowRecord(user, book_id, due_date)

        return f"{user} borrowed '{book.title}', due {due_date.date()}"


async def return_book(user: str, book_id: int) -> str:
    async with lock:
        record: Optional[BorrowRecord] = borrowed.get(book_id)

        if not record:
            return "No record found"

        book = books[book_id]

        now = datetime.now()
        overdue_days = (now - record.due_date).days
        fine = max(0, overdue_days * FINE_PER_DAY)

        await asyncio.sleep(1)

        book.available = True
        borrowed.pop(book_id)

        return f"{user} returned '{book.title}', fine = {fine}"


async def get_overdue() -> List[str]:
    await asyncio.sleep(0.5)

    results: List[str] = []
    now = datetime.now()

    for record in borrowed.values():
        overdue_days = (now - record.due_date).days
        if overdue_days > 0:
            fine = overdue_days * FINE_PER_DAY
            results.append(
                f"{record.user} overdue {overdue_days} days, fine = {fine}"
            )

    return results


# Simulation (Multiple Users)#

async def simulate() -> None:
    async def user_flow(name: str) -> None:
        print(await borrow_book(name, 1))
        await asyncio.sleep(2)
        print(await return_book(name, 1))

    await asyncio.gather(
        user_flow("Alice"),
        user_flow("Bob"),
    )

    print("\nSearch Result:")
    for b in await search_books(category="Programming"):
        print(b)

    print("\nOverdue:")
    print(await get_overdue())




# Run#
if __name__ == "__main__":
    asyncio.run(simulate())