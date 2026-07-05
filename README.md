# EventHub - Event Management Backend API

A RESTful backend API built with Django and Django REST Framework for managing events and reservations.

---

## Features

- Create, update, delete and view events
- Reserve seats for an event
- Automatically updates available seats
- Prevents overbooking
- REST API using Django REST Framework
- SQLite database

---

## Tech Stack

- Python 3.14
- Django 6
- Django REST Framework
- SQLite
- Git & GitHub

---

## Project Structure

```
EventHub/
│
├── eventhub/
│   ├── settings.py
│   ├── urls.py
│
├── events/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│
├── manage.py
├── requirements.txt
└── README.md
```



Go inside project


cd EventHub


Create virtual environment

```
python -m venv venv
```

Activate virtual environment


```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run migrations

```bash
python manage.py migrate
```

Start the server

```bash
python manage.py runserver
```

Server runs at

```
http://127.0.0.1:8000/
```

---

## API Endpoints

### Events

| Method | Endpoint |
|---------|----------|
| GET | /api/events/ |
| POST | /api/events/ |
| PUT | /api/events/<id>/ |
| DELETE | /api/events/<id>/ |

### Reservations

| Method | Endpoint |
|---------|----------|
| GET | /api/reservations/ |
| POST | /api/reservations/ |
| PUT | /api/reservations/<id>/ |
| DELETE | /api/reservations/<id>/ |

---

## Sample Event JSON

```json
{
    "title": "Gourav's Photography",
    "venue": "Bhubaneswar",
    "date": "2026-07-20",
    "total_seats": 100,
    "available_seats": 100
}
```

---

## Sample Reservation JSON

```json
{
    "event": 1,
    "attendee_name": "Deepti Dash",
    "attendee_email": "deeptidash07@gmail.com",
    "seats_reserved": 2
}
```
# Screeenshots 

![https://code.blackbox.ai/?language=markdown&text=alt%20text](image.png)


![alt text](Reservations.png)



