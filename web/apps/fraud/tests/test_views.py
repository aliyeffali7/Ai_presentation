import random

from apps.fraud import services


def test_index_renders_empty_form(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "Nümunə seçin" in response.content.decode()


def test_sample_link_prefills_form(client):
    response = client.get("/?sample=fraud")
    assert response.status_code == 200
    form = response.context["form"]
    assert form.initial["sample_kind"] == "fraud"
    assert "Amount" in form.initial


def test_post_fraud_sample_shows_suspicious_verdict(client):
    sample = services.random_sample("fraud", random.Random(1))
    response = client.post("/", {**sample["features"], "sample_kind": "fraud"})
    html = response.content.decode()
    assert response.context["prediction"].is_fraud
    assert "Şübhəli" in html
    assert "Real etiket" in html


def test_post_normal_sample_shows_normal_verdict(client):
    sample = services.random_sample("normal", random.Random(1))
    response = client.post("/", sample["features"])
    assert not response.context["prediction"].is_fraud
    assert "Normal görünür" in response.content.decode()


def test_post_invalid_values_shows_errors(client):
    sample = services.random_sample("normal", random.Random(1))
    data = {**sample["features"], "Amount": -5, "Hour": 30}
    response = client.post("/", data)
    assert response.context["prediction"] is None
    assert set(response.context["form"].errors) == {"Amount", "Hour"}
