"""Smart Campus Dashboard - Flask REST API."""
from datetime import datetime, timezone

from flask import Flask, jsonify

import data

app = Flask(__name__)


def _attendance_summary():
    departments = []
    total_students = total_present = 0
    for d in data.DEPARTMENTS:
        pct = round(d["present"] / d["students"] * 100, 1)
        departments.append({**d, "absent": d["students"] - d["present"], "percentage": pct})
        total_students += d["students"]
        total_present += d["present"]
    overall = round(total_present / total_students * 100, 1)
    return {
        "overall_percentage": overall,
        "total_students": total_students,
        "present_today": total_present,
        "absent_today": total_students - total_present,
        "departments": departments,
        "weekly_trend": data.WEEKLY_TREND,
    }


@app.get("/api/health")
def health():
    return jsonify({
        "status": "ok",
        "service": "smart-campus-backend",
        "time": datetime.now(timezone.utc).isoformat(),
    })


@app.get("/api/stats")
def stats():
    att = _attendance_summary()
    return jsonify({
        "total_students": att["total_students"],
        "total_faculty": data.FACULTY_COUNT,
        "departments": len(data.DEPARTMENTS),
        "courses": data.COURSES_COUNT,
        "present_today": att["present_today"],
        "attendance_percentage": att["overall_percentage"],
        "upcoming_events": len(data.get_events()),
    })


@app.get("/api/attendance")
def attendance():
    return jsonify(_attendance_summary())


@app.get("/api/announcements")
def announcements():
    return jsonify(data.get_announcements())


@app.get("/api/events")
def events():
    return jsonify(data.get_events())


@app.errorhandler(404)
def not_found(_error):
    return jsonify({"error": "Not found"}), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
