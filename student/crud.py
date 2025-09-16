import json
import os

DATA_FILE = "students.json"

def load_students():
    if not os.path.exists(DATA_FILE):
        return []
    
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as file:
            return json.load(file)
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def save_students(students):
    with open(DATA_FILE, 'w', encoding='utf-8') as file:
        json.dump(students, file, ensure_ascii=False, indent=2)

def create_student(name, department, year, gpa):
    students = load_students()
    
    if students:
        new_id = max(student['id'] for student in students) + 1
    else:
        new_id = 1
    
    new_student = {
        'id': new_id,
        'name': name,
        'department': department,
        'year': int(year),
        'gpa': float(gpa)
    }
    
    students.append(new_student)
    save_students(students)
    return new_student

def read_all_students():
    return load_students()

def read_student_by_id(student_id):
    students = load_students()
    for student in students:
        if student['id'] == student_id:
            return student
    return None

def update_student(student_id, **fields):
    students = load_students()
    for student in students:
        if student['id'] == student_id:
            for key, value in fields.items():
                student[key] = value
            save_students(students)
            return student
    return None

def delete_student(student_id):
    students = load_students()
    for i, student in enumerate(students):
        if student['id'] == student_id:
            del students[i]
            save_students(students)
            return True
    return False

def search_students(keyword):
    students = load_students()
    keyword = keyword.lower()
    results = []
    
    for student in students:
        if (keyword in student['name'].lower() or 
            keyword in student['department'].lower()):
            results.append(student)
    
    return results

def sort_students(field, reverse=False):
    students = load_students()
    
    valid_fields = ['id', 'name', 'department', 'year', 'gpa']
    if field not in valid_fields:
        return students
    
    if field in ['year', 'gpa']:
        return sorted(students, key=lambda x: float(x[field]), reverse=reverse)
    else:
        return sorted(students, key=lambda x: str(x[field]).lower(), reverse=reverse)