import os
import sys

import pytest
from fastapi.testclient import TestClient
from mongomock_motor import AsyncMongoMockClient

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import database  # noqa: E402


@pytest.fixture
def client(monkeypatch):
    """A fresh in-memory MongoDB for every test, wired into every service module."""
    db = AsyncMongoMockClient()["student_management_test"]
    collections = {
        "users_collection": db["users"],
        "courses_collection": db["courses"],
        "enrollments_collection": db["enrollments"],
    }
    from services import courseservice, enrollmentservice, userservice

    for module in (database, userservice, courseservice, enrollmentservice):
        for name, collection in collections.items():
            if hasattr(module, name):
                monkeypatch.setattr(module, name, collection)

    from main import app

    with TestClient(app) as test_client:  # runs the lifespan, which creates the unique indexes
        yield test_client
