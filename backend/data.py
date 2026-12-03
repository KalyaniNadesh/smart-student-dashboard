"""Sample campus data (no database). Dates are relative to today so events are always 'upcoming'."""
from datetime import date, timedelta


def _day(offset):
    return (date.today() + timedelta(days=offset)).isoformat()


DEPARTMENTS = [
    {"name": "Computer Science", "code": "CSE", "students": 520, "present": 478},
    {"name": "AI & Machine Learning", "code": "AIML", "students": 360, "present": 334},
    {"name": "Electronics & Communication", "code": "ECE", "students": 410, "present": 361},
    {"name": "Electrical & Electronics", "code": "EEE", "students": 300, "present": 258},
    {"name": "Mechanical", "code": "ME", "students": 380, "present": 312},
    {"name": "Civil", "code": "CE", "students": 290, "present": 247},
]

WEEKLY_TREND = [
    {"day": "Mon", "percentage": 91.2},
    {"day": "Tue", "percentage": 89.5},
    {"day": "Wed", "percentage": 87.8},
    {"day": "Thu", "percentage": 90.4},
    {"day": "Fri", "percentage": 84.6},
]

FACULTY_COUNT = 148
COURSES_COUNT = 64


def get_announcements():
    return [
        {"id": 1, "title": "End-semester exam timetable published",
         "message": "Check the exam cell notice board and portal for the final timetable.",
         "category": "Exam", "priority": "high", "date": _day(0)},
        {"id": 2, "title": "Library open till 10 PM during exams",
         "message": "Extended library hours start next Monday for all students.",
         "category": "Library", "priority": "medium", "date": _day(-1)},
        {"id": 3, "title": "Placement drive registration",
         "message": "Final-year students must register on the placement portal by Friday.",
         "category": "Placement", "priority": "high", "date": _day(-2)},
        {"id": 4, "title": "Campus Wi-Fi maintenance",
         "message": "Wi-Fi will be unavailable on Saturday from 2 PM to 4 PM.",
         "category": "IT", "priority": "low", "date": _day(-3)},
    ]


def get_events():
    events = [
        {"id": 1, "title": "DevOps & Cloud Workshop", "venue": "Seminar Hall A", "date": _day(3), "time": "10:00 AM", "type": "Workshop"},
        {"id": 2, "title": "Hackathon 2.0", "venue": "Innovation Lab", "date": _day(7), "time": "09:00 AM", "type": "Competition"},
        {"id": 3, "title": "Guest Lecture: Generative AI", "venue": "Main Auditorium", "date": _day(10), "time": "02:00 PM", "type": "Lecture"},
        {"id": 4, "title": "Annual Sports Meet", "venue": "College Ground", "date": _day(15), "time": "08:30 AM", "type": "Sports"},
        {"id": 5, "title": "Arts Fest", "venue": "Open Air Theatre", "date": _day(21), "time": "05:00 PM", "type": "Cultural"},
    ]
    today = date.today()
    for e in events:
        e["days_left"] = (date.fromisoformat(e["date"]) - today).days
    return sorted(events, key=lambda e: e["date"])
