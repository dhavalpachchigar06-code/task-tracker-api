
from app import app

def test_home():
    assert app is not None

def test_task_filter():
    routes = [route.path for route in app.routes]
    assert "/tasks/filter" in routes
