# Event Booking Application

##Overview

This is a full-stack web application that allows users to book events from predefined time slots using a calendar interface.

The system includes:

* User authentication (Login/Signup)
* Category-based event filtering
* Weekly calendar view
* Admin panel for slot management



## Tech Stack

###Frontend

* Angular (Standalone Components)
* TypeScript
* CSS (Custom responsive UI)

###Backend

* FastAPI (Python)
* SQLAlchemy ORM
* SQLite Database


##Features
###User Features
* Login and Signup
* Select preferred event categories (Cat 1, Cat 2, Cat 3)
* View events in a weekly calendar (Google Calendar-style grid)
* Book available time slots
* Cancel booked slots
* Filter events based on selected categories


###Admin Features
* Add new event slots
* Define:

  * Category
  * Day (Mon–Sun)
  * Time (start & end)
* View slot availability


###Calendar Features
* Week-based navigation
* Time-grid layout
* One user per slot restriction
* Booked slots are visible but disabled


##Authentication & Security
* JWT-based login system
* Route protection using Angular Auth Guard
* Logout clears session and restricts access


##Database Design
###Tables:

* **User**
* **Slot**
* **Booking**

###Relationships:

* One user → many bookings
* One slot → one booking (enforced using unique constraint)


##How to Run the Project
###Backend Setup
```bash
cd backend
pip install fastapi uvicorn sqlalchemy passlib[bcrypt] python-jose
uvicorn main:app --reload
```

Backend runs on:

```
http://127.0.0.1:8000
```

---

###2.Frontend Setup

```bash
cd frontend
npm install
ng serve
```

Frontend runs on:

```
http://localhost:4200
```

---

##Test Flow
1. Signup a new user
2. Login
3. Go to Admin → Add slots
4. Go to Calendar → View slots
5. Book a slot
6. Cancel booking
7. Change preferences → filter events


##Important Notes

* After database changes, delete `events.db` and restart backend
* Ensure backend is running before frontend
* Category names must match exactly (e.g., "Cat 1")


## Future Enhancements
* Role-based access (Admin/User separation)
* Token expiration handling
* Drag-and-drop calendar UI
* Notifications for bookings
* Database upgrade (PostgreSQL)



##Design Approach
The application follows a modular architecture with clear separation between frontend and backend. The calendar UI is implemented using a dynamic grid layout, and booking constraints are enforced at the database level.

##Author
Developed by Prudhvi Nandru as part of a technical assessment.


