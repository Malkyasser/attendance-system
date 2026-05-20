from flask import Flask, render_template, request, redirect, url_for, flash
import os
from data import save_attendance, get_all_attendance, generate_stats
from datetime import datetime

app = Flask(__name__)
app.secret_key = "attendance_secret_key"

UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), "static", "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# The doctor sets this code (you can change it)
DOCTOR_CODE = "DOC2024"


@app.route("/", methods=["GET", "POST"])
def student():
    if request.method == "POST":
        student_id = request.form.get("student_id", "").strip()
        name = request.form.get("name", "").strip()
        code = request.form.get("code", "").strip()
        photo = request.files.get("photo")

        # Validation
        if not student_id or not name or not code:
            flash("Please fill in all fields.", "error")
            return redirect(url_for("student"))

        if code != DOCTOR_CODE:
            flash("Wrong code! Ask your doctor for the correct code.", "error")
            return redirect(url_for("student"))

        if not photo or photo.filename == "":
            flash("Photo is required.", "error")
            return redirect(url_for("student"))

        # Save photo
        photo_filename = f"{student_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
        photo.save(os.path.join(UPLOAD_FOLDER, photo_filename))

        # Save attendance record
        save_attendance(student_id, name, photo_filename)

        flash(f"Attendance recorded! Welcome, {name} ✅", "success")
        return redirect(url_for("student"))

    return render_template("student.html")


@app.route("/dashboard")
def dashboard():
    records = get_all_attendance()
    stats = generate_stats(records)
    return render_template("dashboard.html", records=records, stats=stats)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
