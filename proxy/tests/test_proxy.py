"""Unit tests for containerized proxy project."""

import pytest
from fastapi.testclient import TestClient
from proxy.app.converter import (
    clean_json_output_text,
    convert_iti_to_openai_response,
    convert_openai_to_iti_payload,
)
from proxy.app.main import app
from proxy.app.models import OpenAIChatCompletionRequest, OpenAIChatMessage

client = TestClient(app)


def test_get_root():
    """Test GET / endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "status": "running",
        "service": "Enterprise AI Proxy",
    }


def test_get_health():
    """Test GET /health endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_list_models():
    """Test GET /v1/models endpoint."""
    response = client.get("/v1/models")
    assert response.status_code == 200
    data = response.json()
    assert data["object"] == "list"
    assert len(data["data"]) >= 1


def test_clean_json_output_text():
    """Test preamble stripping for structured output JSON."""
    raw = 'We will now output using tool.{\n  "vendorName": "Company"\n}'
    cleaned = clean_json_output_text(raw)
    assert cleaned == '{\n  "vendorName": "Company"\n}'


def test_converter_text_chat():
    """Test converting standard text chat request."""
    request = OpenAIChatCompletionRequest(
        model="deepseek.v3.2",
        messages=[
            OpenAIChatMessage(role="system", content="You are helpful."),
            OpenAIChatMessage(role="user", content="Hello world!"),
        ],
        temperature=0.0,
    )

    endpoint, iti_payload = convert_openai_to_iti_payload(request)

    assert endpoint == "/student/chat"
    assert iti_payload["model_id"] == "deepseek.v3.2"
    assert iti_payload["system_prompt"] == "You are helpful."
    assert len(iti_payload["messages"]) == 1
    assert iti_payload["messages"][0] == {"role": "user", "content": "Hello world!"}
