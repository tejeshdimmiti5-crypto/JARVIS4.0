import asyncio

from app import multi_ai
from app.multi_ai import ModelResponse


def test_configured_models_only_lists_providers_with_credentials(monkeypatch):
    for key in ("GEMINI_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_API_KEY", "OLLAMA_BASE_URL"):
        monkeypatch.delenv(key, raising=False)
    monkeypatch.setenv("GEMINI_API_KEY", "gemini-test")
    monkeypatch.setenv("OPENAI_API_KEY", "openai-test")
    models = multi_ai.configured_models()
    assert models == [
        {"provider": "gemini", "model": "gemini-3.5-flash-lite"},
        {"provider": "openai", "model": "gpt-5-mini"},
    ]


def test_compare_models_filters_to_user_selected_configured_providers(monkeypatch):
    monkeypatch.setattr(multi_ai, "configured_models", lambda: [
        {"provider": "gemini", "model": "gemini-3.5-flash-lite"},
        {"provider": "openai", "model": "gpt-5-mini"},
        {"provider": "anthropic", "model": "claude-sonnet-4-5"},
    ])
    calls = []

    async def fake_ask(provider, model, prompt):
        calls.append(provider)
        return ModelResponse(provider, model, f"{provider} answer", True)

    monkeypatch.setattr(multi_ai, "ask_model", fake_ask)
    results = asyncio.run(multi_ai.compare_models("question", ["openai", "anthropic"]))

    assert calls == ["openai", "anthropic"]
    assert [item.provider for item in results] == ["openai", "anthropic"]


def test_synthesis_returns_single_provider_answer_without_extra_api_call(monkeypatch):
    async def unexpected_call(*args, **kwargs):
        raise AssertionError("single provider should not trigger another model request")

    monkeypatch.setattr(multi_ai, "ask_model", unexpected_call)
    answer = asyncio.run(multi_ai.synthesize(
        "question",
        [ModelResponse("gemini", "gemini-3.5-flash-lite", "one answer", True)],
    ))
    assert answer == "one answer"


def test_synthesis_falls_back_to_first_valid_answer_when_synthesis_fails(monkeypatch):
    async def failed_call(*args, **kwargs):
        return ModelResponse("gemini", "gemini-3.5-flash-lite", "", False, "provider unavailable")

    monkeypatch.setattr(multi_ai, "ask_model", failed_call)
    answer = asyncio.run(multi_ai.synthesize(
        "question",
        [
            ModelResponse("openai", "gpt-5-mini", "first answer", True),
            ModelResponse("anthropic", "claude-sonnet-4-5", "second answer", True),
        ],
    ))
    assert answer == "first answer"
