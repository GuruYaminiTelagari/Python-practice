
import os
import sys
import random
import json
import re
import math
from datetime import datetime
from collections import Counter
# 1️⃣ sys – Getting student name from command line
if len(sys.argv) > 1:
    student_name = sys.argv[1]
else:
    student_name = "Guest"
# 2️⃣ random – Generate student ID
student_id = random.randint(1000, 9999)
# 3️⃣ datetime – Registration time
registration_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
# 4️⃣ re – Validate email
email = "student123@gmail.com"
if re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email):
    email_status = "Valid Email"
else:
    email_status = "Invalid Email"
# 5️⃣ math – Calculate grade percentage
marks = [85, 90, 78, 92]
total = sum(marks)
percentage = math.ceil(total / len(marks))
# 6️⃣ collections – Count subject grades
grade_count = Counter(marks)

# 7️⃣ json – Convert data to JSON format
student_data = {
    "name": student_name,
    "student_id": student_id,
    "email": email,
    "email_status": email_status,
    "percentage": percentage,
    "grade_frequency": dict(grade_count),
    "registered_at": registration_time
}
json_data = json.dumps(student_data, indent=4)
# 8️⃣ os – Save JSON data to file
if not os.path.exists("students"):
    os.mkdir("students")
file_path = os.path.join("students", f"{student_id}.json")
with open(file_path, "w") as file:
    file.write(json_data)
print("Student registered successfully!")
print(json_data)