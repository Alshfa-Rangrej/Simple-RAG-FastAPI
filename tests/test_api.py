from unittest.mock import MagicMock
from fastapi.testclient import TestClient
import main

client = TestClient(main.app)

def test_ask_success(monkeypatch):
    fake_chain = MagicMock()
    fake_chain.invoke.return_value = "Mocked RAG answer"
    monkeypatch.setattr(main, "rag_chain", fake_chain)

    res = client.post("/ask", json={"question": "What is this PDF about?"})
    assert res.status_code == 200
    assert res.json() == {"status": "success 200", "result": "Mocked RAG answer"}
    fake_chain.invoke.assert_called_once_with("What is this PDF about?")

def test_ask_short_question_422():
    res = client.post("/ask", json={"question": "x"})
    assert res.status_code == 422

def test_format_docs():
    d1 = MagicMock(page_content="First chunk")
    d2 = MagicMock(page_content="Second chunk")
    assert main.format_docs([d1, d2]) == "First chunk\n\nSecond chunk"