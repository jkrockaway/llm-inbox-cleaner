import pytest
from pydantic import ValidationError
from types import SimpleNamespace
from unittest.mock import Mock, patch
from app.config import settings
from app.llm import classify_email, classify_with_local_model, classify_with_openai
from app.models import Classification, Email


#
@pytest.fixture
def sample_email():
    return Email(
        id="message-123",
        sender="friend@example.com",
        subject="Dinner tonight?",
        body="Want to grab dinner after class?",
    )


#
def make_openai_response(content: str):
    return SimpleNamespace(
        choices=[
            SimpleNamespace(
                message=SimpleNamespace(content=content),
            )
        ]
    )


#
def test_classify_email_uses_openai_provider(monkeypatch, sample_email):
    expected = Classification(
        category="Personal",
        confidence=0.93,
        reason="Personal dinner invitation",
    )

    monkeypatch.setattr(settings, "llm_provider", "openai")

    with patch("app.llm.classify_with_openai", return_value=expected) as mock_openai:
        result = classify_email(sample_email)

    assert result == expected
    mock_openai.assert_called_once_with(sample_email)


#
def test_classify_email_uses_local_provider(monkeypatch, sample_email):
    expected = Classification(
        category="Personal",
        confidence=0.93,
        reason="Personal dinner invitation",
    )

    monkeypatch.setattr(settings, "llm_provider", "ollama")

    with patch(
        "app.llm.classify_with_local_model", return_value=expected
    ) as mock_local:
        result = classify_email(sample_email)

    assert result == expected
    mock_local.assert_called_once_with(sample_email)


#
def test_classify_email_rejects_unknown_provider(monkeypatch, sample_email):
    monkeypatch.setattr(settings, "llm_provider", "anthropic")

    with pytest.raises(ValueError, match="Unknown LLM provider"):
        classify_email(sample_email)


#
def test_classify_with_openai_parses_valid_response(monkeypatch, sample_email):
    monkeypatch.setattr(settings, "openai_api_key", "test-api-key")
    monkeypatch.setattr(settings, "llm_model", "gpt-test")

    mock_client = Mock()
    mock_client.chat.completions.create.return_value = make_openai_response(
        '{"category": "Personal", "confidence": 0.93, "reason": "Dinner invitation"}'
    )

    with patch("app.llm.OpenAI", return_value=mock_client) as mock_openai_class:
        result = classify_with_openai(sample_email)

    assert result == Classification(
        category="Personal",
        confidence=0.93,
        reason="Dinner invitation",
    )
    mock_openai_class.assert_called_once_with(api_key="test-api-key")
    mock_client.chat.completions.create.assert_called_once()

    request = mock_client.chat.completions.create.call_args.kwargs
    assert request["model"] == "gpt-test"
    assert request["response_format"] == {"type": "json_object"}
    assert request["messages"][0]["role"] == "system"
    assert request["messages"][1]["role"] == "user"
    assert "Dinner tonight?" in request["messages"][1]["content"]


#
def test_classify_with_openai_rejects_invalid_category(sample_email):
    mock_client = Mock()
    mock_client.chat.completions.create.return_value = make_openai_response(
        '{"category": "Receipts", "confidence": 0.91, "reason": "Purchase confirmation"}'
    )

    with patch("app.llm.OpenAI", return_value=mock_client):
        with pytest.raises(ValidationError, match="Unknown category"):
            classify_with_openai(sample_email)


def test_classify_with_local_model_parses_valid_response(monkeypatch, sample_email):
    monkeypatch.setattr(settings, "llm_model", "llama-test")

    mock_response = Mock()
    mock_response.json.return_value = {
        "message": {
            "content": '{"category": "School", "confidence": 0.88, "reason": "Academic email"}'
        }
    }

    with patch("app.llm.httpx.post", return_value=mock_response) as mock_post:
        result = classify_with_local_model(sample_email)

    assert result == Classification(
        category="School",
        confidence=0.88,
        reason="Academic email",
    )
    mock_response.raise_for_status.assert_called_once()
    mock_post.assert_called_once()

    request = mock_post.call_args.kwargs
    assert request["json"]["model"] == "llama-test"
    assert request["json"]["format"] == "json"
    assert request["json"]["stream"] is False
    assert request["timeout"] == 120


#
def test_classify_with_local_model_rejects_malformed_json(sample_email):
    mock_response = Mock()
    mock_response.json.return_value = {"message": {"content": "not-json"}}

    with patch("app.llm.httpx.post", return_value=mock_response):
        with pytest.raises(ValidationError):
            classify_with_local_model(sample_email)
