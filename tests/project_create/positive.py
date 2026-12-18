from tests.project_create.create import PROJECT_CREATE_URL, create_project_payload

def test_create_project_success(api_session):

    payload = create_project_payload()

    response = api_session.post(
        PROJECT_CREATE_URL,
        json=payload
    )

    assert response.status_code in [200, 201], response.text

    project = response.json()

    assert project["name"] == payload["name"]

    assert project["project_type"] == payload["project_type"]

    assert project.get("id") is not None

    assert project["is_draft"] is False

    print("Project created successfully:", project["name"])
    print("Project ID:", project["id"])


def test_create_project_default_status(api_session):

    payload = create_project_payload()

    response = api_session.post(
        PROJECT_CREATE_URL,
        json=payload
    )

    assert response.status_code in [200, 201], response.text

    project = response.json()

    status = project["project_status"]

    assert status["is_classification_done"] is False
    assert status["is_cable_sizing_done"] is False
    assert status["is_pricing_done"] is False
    assert status["is_legend_done"] is False

    assert status["legend_detection_progress"] == 0
    assert status["legend_counting_progress"] == 0
    assert status["cable_length_detection_progress"] == 0


def test_create_project_configuration(api_session):

    payload = create_project_payload()

    response = api_session.post(
        PROJECT_CREATE_URL,
        json=payload
    )

    assert response.status_code in [200, 201], response.text

    project = response.json()

    print("Returned project fields:", project.keys())

    config = project.get("config", project.get("setup"))

    assert config is not None
    assert config["discipline"] == "electrical"
    assert config["region"] == "BD"
    assert "takeoff" in config["modules"]
    assert "cable_length" in config["tools"]
    assert "symbol_count" in config["tools"]