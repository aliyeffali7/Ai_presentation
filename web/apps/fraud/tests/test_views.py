import random

import pytest

from apps.fraud import services


def post_sample(client, kind):
    sample = services.random_sample(kind, random.Random(1))
    return client.post("/", {"sample_id": sample["id"]})


def test_index_asks_to_choose_a_sample(client):
    html = client.get("/").content.decode()
    assert "Nümunə seçin" in html
    assert "sample_id" not in html


def test_sample_link_shows_transaction(client):
    response = client.get("/?sample=fraud")
    assert response.context["sample"]["kind"] == "fraud"
    assert "sample_id" in response.content.decode()


def test_post_fraud_sample_shows_suspicious_verdict_and_reasons(client):
    response = post_sample(client, "fraud")
    html = response.content.decode()
    assert response.context["prediction"].is_fraud
    assert "Şübhəli" in html
    assert "Niyə belə qərar?" in html
    assert "qeyri-adi" in html


def test_post_normal_sample_shows_normal_verdict(client):
    response = post_sample(client, "normal")
    assert not response.context["prediction"].is_fraud
    assert "Normal görünür" in response.content.decode()


@pytest.mark.parametrize("value", ["", "abc", "-1", "9999"])
def test_bad_sample_id_is_rejected(client, value):
    assert client.post("/", {"sample_id": value}).status_code == 400
