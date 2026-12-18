import copy
import uuid
import requests
import pytest

from conftest import BASE_URL

PROJECT_CREATE_URL = f"{BASE_URL}/v1/projects/"

def create_project_payload():
    return {
        "name": f"API Test {uuid.uuid4().hex[:8]}",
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
            "legend_pages": {},
            "legend_counting_pages": {},
            "cable_length_pages": {},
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