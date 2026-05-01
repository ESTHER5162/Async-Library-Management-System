Async Library Management System


Project Description

This project is an asynchronous Library Management System developed using Python. 
It simulates how a digital library operates by allowing users to search for books, borrow them, return them, and track overdue records.

The system uses asynchronous programming ('asyncio') to handle multiple users at the same time, ensuring that operations like borrowing and returning books are handled efficiently and safely. A locking mechanism is also implemented to prevent multiple users from borrowing the same book simultaneously.


Assignment Objective

The objective of this assignment is to:

* Demonstrate understanding of asynchronous programming in Python
* Implement concurrency control using locks
* Design simple data models using 'dataclass'
* Simulate real-world API behavior without a web framework
* Handle multiple user interactions concurrently
* Apply logic for due dates and fine calculation

 Future Improvements

* Integrate a real database (SQLite, PostgreSQL)
* Convert the system into a RESTful API using FastAPI
* Add user authentication and authorization
* Build a frontend interface (web or mobile app)
* Add book reservation functionality
* Implement email or SMS notifications for overdue books

Technologies Used

* Python 3
* Asyncio (for asynchronous operations)
* Dataclasses (for structured data models)
* Datetime module (for due dates and fines)

API Endpoints (Simulated)

 Search Books

bash
search_books(title=None, author=None, category=None)

 Borrow Book

bash
borrow_book(user, book_id)

### 3. Return Book

bash
return_book(user, book_id)


 Get Overdue Records

bash
get_overdue()



#Run the Application

### Bash Command

bash
python main.py



# Running the API (Simulation)

* The system runs a simulation of multiple users (Alice and Bob)
* Both users attempt to borrow the same book concurrently
* The system uses a lock to ensure only one user succeeds
* After borrowing, the book is returned and records are updated



## Sample Output

bash
Alice borrowed 'Python Basics', due 2026-05-08
Book already borrowed
Alice returned 'Python Basics', fine = 0
Bob returned 'Python Basics', fine = 0

Search Result:
Book(id=1, title='Python Basics', author='John Doe', category='Programming', available=True)

Overdue:
[]



##  Author
Esther Mamie Sowa
