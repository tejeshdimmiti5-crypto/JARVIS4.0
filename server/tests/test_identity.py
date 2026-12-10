from app.main import ChatRequest, build_prompt


def test_chat_prompt_defines_jarvis_identity_and_provider_distinction():
    prompt = build_prompt(ChatRequest(question="Who are you and who created you?"))

    assert "You are JARVIS" in prompt
    assert "not Google Gemini" in prompt
    assert "not who you are or who created the JARVIS application" in prompt
    assert "do not claim Google created the application" in prompt
