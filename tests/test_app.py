import pytest
import app as task_app


@pytest.fixture
def client():
    task_app.tasks.clear()
    task_app.next_id = 1
    task_app.app.config["TESTING"] = True
    with task_app.app.test_client() as client:
        yield client


def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Cloud Task Tracker" in response.data


def test_add_task(client):
    response = client.post("/add", data={"title": "Finish cloud DA"}, follow_redirects=True)
    assert response.status_code == 200
    assert b"Finish cloud DA" in response.data


def test_complete_task(client):
    client.post("/add", data={"title": "Test task"})
    response = client.post("/complete/1", follow_redirects=True)
    assert response.status_code == 200
    assert task_app.tasks[0]["completed"] is True


def test_delete_task(client):
    client.post("/add", data={"title": "Temporary task"})
    response = client.post("/delete/1", follow_redirects=True)
    assert response.status_code == 200
    assert len(task_app.tasks) == 0


def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json == {
        "status": "Cloud Task Tracker is running"
    }
