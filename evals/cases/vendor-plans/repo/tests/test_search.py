from support import World


def names(response):
    return [vendor["name"] for vendor in response.body["vendors"]]


def test_best_match_first():
    w = World()
    assert names(w.call("GET", "/vendors/search", "tok-city", query={"q": "road signs"})) == ["Aldo Signs"]
    assert names(w.call("GET", "/vendors/search", "tok-city", query={"q": "roads signs paving"})) == [
        "Corin Paving",
        "Aldo Signs",
    ]


def test_keywords_belong_to_one_client():
    w = World()
    w.call("PUT", f"/vendors/{w.paving.id}/keywords", "tok-city", {"keywords": ["asphalt"]})
    assert names(w.call("GET", "/vendors/search", "tok-city", query={"q": "asphalt"})) == ["Corin Paving"]
    assert names(w.call("GET", "/vendors/search", "tok-rail", query={"q": "asphalt"})) == []
