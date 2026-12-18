
import uuid

from conftest import BASE_URL


PROJECT_URL = f"{BASE_URL}/v1/projects/"


def test_project_end_to_end(api_session):

    project_name = f"API Integration Test {uuid.uuid4().hex[:8]}"

    payload = {
        "name": project_name,
        "project_type": "Electrical (BD)",
        "scale": 0,
        "project_status": {
            "is_classification_done": False,
            "is_cable_sizing_done": False,
            "is_pricing_done": False,
            "is_legend_done": False,
            "is_legend_detection_done": False,
            "is_legend_counting_done": False,
            "is_cable_length_detection_done": False,
            "is_cable_length_done": False,
            "classification_service_run_complete": False,
            "legend_detection_service_run_complete": False,
            "legend_counting_service_run_complete": False,
            "cable_length_service_run_complete": False,
            "total_legend_pages": 0,
            "total_counting_pages": 0,
            "total_cable_length_pages": 0,
            "legend_detection_progress": 0,
            "legend_counting_progress": 0,
            "cable_length_detection_progress": 0
        },
        "client_name": "",
        "location": None,
        "start_date": None,
        "due_date": None,
        "measurement_unit": None,
        "legend_management": "project_legend",
        "is_draft": False,
        "source": None,
        "rate_zone": None,
        "meta_data": None,
        "setup": {
            "modules": ["takeoff"],
            "discipline": "electrical",
            "region": "BD",
            "tools": ["cable_length", "symbol_count"]
        }
    }

    project_id = None

    try:
        # 1. CREATE PROJECT
        create_response = api_session.post(
            PROJECT_URL,
            json=payload
        )

        print("\nCREATE STATUS:", create_response.status_code)
        print("CREATE RESPONSE:", create_response.text)

        assert create_response.status_code == 201

        created_project = create_response.json()
        project_id = created_project["id"]

        assert created_project["name"] == project_name
        assert project_id is not None

        print("Created Project ID:", project_id)

        # 2. GET PROJECT DETAILS
        details_response = api_session.get(
            f"{PROJECT_URL}{project_id}"
        )

        print("\nDETAILS STATUS:", details_response.status_code)

        assert details_response.status_code == 200

        project_details = details_response.json()

        assert project_details["id"] == project_id
        assert project_details["name"] == project_name
        assert project_details["project_type"] == "Electrical (BD)"

        # 3. GET PROJECT LIST
        list_response = api_session.get(
            f"{BASE_URL}/v1/projects/list"
        )

        print("\nLIST STATUS:", list_response.status_code)

        assert list_response.status_code == 200

        projects = list_response.json()

        assert isinstance(projects, list)

        project_ids = [project["id"] for project in projects]

        assert project_id in project_ids

        print("Project found in project list.")

    finally:
        # 4. DELETE PROJECT (even if an earlier assertion fails)
        if project_id:
            delete_response = api_session.delete(
                f"{PROJECT_URL}{project_id}"
            )

            print("\nDELETE STATUS:", delete_response.status_code)

            assert delete_response.status_code == 204

            print("Test project deleted successfully.")
