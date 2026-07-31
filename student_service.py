students = [
    {
        "id": "SV001",
        "name": "Nguyen Van A",
        "email": "a@gmail.com",
        "age": 20
    },
    {
        "id": "SV002",
        "name": "Tran Thi B",
        "email": "b@gmail.com",
        "age": 18
    },
    {
        "id": "SV003",
        "name": "Le Van C",
        "email": "c@gmail.com",
        "age": 22
    },
    {
        "id": "SV004",
        "name": "Pham Thi D",
        "email": "d@gmail.com",
        "age": 19
    },
    {
        "id": "SV005",
        "name": "Hoang Van E",
        "email": "e@gmail.com",
        "age": 21
    }
]


def get_all_students():
    return students


def get_student_by_id(student_id):
    for student in students:
        if student["id"] == student_id:
            return student
    return None


def search_students(name):
    result = []

    for student in students:
        if name.lower() in student["name"].lower():
            result.append(student)

    return result


def filter_students(max_age):
    result = []

    for student in students:
        if student["age"] <= max_age:
            result.append(student)
    return result


def add_student(student):
    for s in students:
        if s["id"] == student.id:
            return {
                "statusCode": 400,
                "message": "Mã sinh viên bị trùng"
            }

        if s["email"] == student.email:
            return {
                "statusCode": 400,
                "message": "Email bị trùng"
            }

    students.append(student.model_dump())

    return {
        "statusCode": 201,
        "message": "Student created",
        "data": student.model_dump()
    }

