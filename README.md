# Student Management API

A small FastAPI service for a school: create students and facilitators, create courses, enrol students and record grades. MongoDB through the async Motor driver, with Pydantic models for every request and response.

![UML diagram of the models, services and API layers](diagram.png)

## Endpoints

Interactive docs are at `/docs` (Swagger UI) and `/redoc` once the server is running.

| Method | Path | What it does | Errors |
|---|---|---|---|
| `POST` | `/users` | Create a student or facilitator | `400` email taken, `422` bad email or role |
| `GET` | `/users/{id}` | Fetch a user | `400` malformed id, `404` not found |
| `POST` | `/courses` | Create a course | `400` title taken |
| `GET` | `/courses/{id}` | Fetch a course | `400` malformed id, `404` not found |
| `POST` | `/enrollments` | Enrol a student in a course | `400` already enrolled or malformed id, `404` student or course not found |
| `PATCH` | `/enrollments/grade` | Record a grade from 0 to 100 | `404` not enrolled, `422` grade out of range |

## Design notes

- **Three layers.** `api/` holds the routes, `services/` the rules, `models/` the Pydantic schemas. Routes never touch the database directly.
- **The database enforces uniqueness.** Unique indexes on user email, course title and the (student, course) pair are created at startup. The services also check first to give a clear message, but the index is what stops two simultaneous requests from creating duplicates.
- **Client errors stay client errors.** A malformed id returns `400`, a missing record `404` and invalid input `422`, never a `500`.
- **Grades update in one step.** `find_one_and_update` changes and returns the enrolment in a single round trip, so no other write can slip in between.
- **Configuration from the environment:** `MONGO_URL` (default `mongodb://localhost:27017`) and `MONGO_DB` (default `student_management`).

## Run it

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload     # needs MongoDB on MONGO_URL; open http://localhost:8000/docs
```

## Tests

```bash
pip install -r requirements-dev.txt
pytest
```

12 tests run against an in-memory MongoDB (mongomock-motor), so no database server is needed. They cover creation and lookup, duplicate emails, titles and enrolments, malformed and unknown ids, role checks and grade limits. GitHub Actions runs them on every push.
