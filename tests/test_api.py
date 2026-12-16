def make_user(client, email="ada@example.com", role="student"):
    response = client.post("/users", json={"name": "Ada", "email": email, "role": role})
    assert response.status_code == 201, response.text
    return response.json()


def make_course(client, title="Databases"):
    response = client.post("/courses", json={
        "title": title, "description": "Modelling and queries", "facilitator_name": "Mr Obi"
    })
    assert response.status_code == 201, response.text
    return response.json()


def test_root(client):
    assert client.get("/").status_code == 200


def test_create_and_fetch_user(client):
    user = make_user(client)
    response = client.get(f"/users/{user['id']}")
    assert response.status_code == 200
    assert response.json()["email"] == "ada@example.com"


def test_duplicate_email_is_rejected(client):
    make_user(client)
    response = client.post("/users", json={"name": "Ada 2", "email": "ada@example.com", "role": "student"})
    assert response.status_code == 400


def test_invalid_email_and_role_are_rejected(client):
    assert client.post("/users", json={"name": "A", "email": "not-an-email", "role": "student"}).status_code == 422
    assert client.post("/users", json={"name": "A", "email": "a@example.com", "role": "admin"}).status_code == 422


def test_bad_and_unknown_ids(client):
    assert client.get("/users/not-an-id").status_code == 400
    assert client.get("/users/507f1f77bcf86cd799439011").status_code == 404
    assert client.get("/courses/not-an-id").status_code == 400
    assert client.get("/courses/507f1f77bcf86cd799439011").status_code == 404


def test_duplicate_course_title_is_rejected(client):
    make_course(client)
    response = client.post("/courses", json={
        "title": "Databases", "description": "Again", "facilitator_name": "Mrs Eze"
    })
    assert response.status_code == 400


def test_enrol_and_grade(client):
    student = make_user(client)
    course = make_course(client)
    body = {"student_id": student["id"], "course_id": course["id"]}

    enrolled = client.post("/enrollments", json=body)
    assert enrolled.status_code == 201
    assert enrolled.json()["grade"] is None

    graded = client.patch("/enrollments/grade", json={**body, "grade": 78.5})
    assert graded.status_code == 200
    assert graded.json()["grade"] == 78.5


def test_student_cannot_enrol_twice(client):
    student = make_user(client)
    course = make_course(client)
    body = {"student_id": student["id"], "course_id": course["id"]}
    assert client.post("/enrollments", json=body).status_code == 201
    assert client.post("/enrollments", json=body).status_code == 400


def test_only_students_can_enrol(client):
    facilitator = make_user(client, email="obi@example.com", role="facilitator")
    course = make_course(client)
    response = client.post("/enrollments", json={"student_id": facilitator["id"], "course_id": course["id"]})
    assert response.status_code == 404


def test_enrolment_with_malformed_ids_is_a_client_error(client):
    response = client.post("/enrollments", json={"student_id": "nope", "course_id": "nope"})
    assert response.status_code == 400


def test_grade_must_be_between_0_and_100(client):
    student = make_user(client)
    course = make_course(client)
    body = {"student_id": student["id"], "course_id": course["id"]}
    client.post("/enrollments", json=body)
    assert client.patch("/enrollments/grade", json={**body, "grade": 101}).status_code == 422
    assert client.patch("/enrollments/grade", json={**body, "grade": -1}).status_code == 422


def test_grading_requires_an_enrolment(client):
    student = make_user(client)
    course = make_course(client)
    response = client.patch("/enrollments/grade", json={
        "student_id": student["id"], "course_id": course["id"], "grade": 50
    })
    assert response.status_code == 404
