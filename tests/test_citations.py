from assistant.app import check_citations
from assistant.load import read_policies

SOURCES = [{"source_id": "refund-policy#return-window"}]


def test_real_source_passes():
    assert check_citations("30 days [refund-policy#return-window].", SOURCES) == "ok"


def test_made_up_source_goes_to_a_person():
    assert "made-up" in check_citations("90 days [refund-policy#vip].", SOURCES)


def test_no_source_goes_to_a_person():
    assert "no source" in check_citations("30 days.", SOURCES)


def test_old_policy_is_marked_out_of_date():
    current = {source_id: is_current for source_id, *_, is_current in read_policies()}
    assert current["refund-policy#return-window"] and not current["refund-policy-2024#return-window"]
