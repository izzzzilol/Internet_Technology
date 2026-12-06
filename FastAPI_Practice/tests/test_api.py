def test_get_projects_empty(client):
    response = client.get("/v1/projects/")

    assert response.status_code == 200
    assert response.json() == []


def test_create_project(client):
    response = client.post(
        "/v1/projects/",
        json={"name": "Test project", "description": "Project for automated testing"},
    )

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "Test project"
    assert data["description"] == "Project for automated testing"
    assert "id" in data


def test_get_project_by_id(client):
    create_response = client.post(
        "/v1/projects/",
        json={"name": "Project for search", "description": "Testing project search"},
    )

    project_id = create_response.json()["id"]

    response = client.get(f"/v1/projects/{project_id}")

    assert response.status_code == 200
    assert response.json()["id"] == project_id
    assert response.json()["name"] == "Project for search"


def test_get_nonexistent_project(client):
    response = client.get("/v1/projects/999999")

    assert response.status_code == 404


def test_create_duplicate_project(client):
    project_data = {
        "name": "Duplicate project",
        "description": "Testing duplicate names",
    }

    first_response = client.post("/v1/projects/", json=project_data)

    second_response = client.post("/v1/projects/", json=project_data)

    assert first_response.status_code == 201
    assert second_response.status_code == 409
