
"""
Purpose:
Tests the RFM scoring function using sample customer data.
"""

from services.rfm_service import calculate_rfm_scores


def test_rfm_scoring():

    records = [
        {
            "survey_response_id": "C001",
            "rfm_recency": 10,
            "rfm_frequency": 100,
            "rfm_monetary": 5000
        },
        {
            "survey_response_id": "C002",
            "rfm_recency": 30,
            "rfm_frequency": 50,
            "rfm_monetary": 2500
        },
        {
            "survey_response_id": "C003",
            "rfm_recency": 60,
            "rfm_frequency": 20,
            "rfm_monetary": 1000
        },
        {
            "survey_response_id": "C004",
            "rfm_recency": 90,
            "rfm_frequency": 10,
            "rfm_monetary": 500
        },
        {
            "survey_response_id": "C005",
            "rfm_recency": 120,
            "rfm_frequency": 5,
            "rfm_monetary": 200
        },
        {
            "survey_response_id": "C006",
            "rfm_recency": 150,
            "rfm_frequency": 2,
            "rfm_monetary": 100
        }
    ]

    result = calculate_rfm_scores(records)

    assert len(result) == 6

    for customer in result:

        assert 1 <= customer["r_score"] <= 3
        assert 1 <= customer["f_score"] <= 3
        assert 1 <= customer["m_score"] <= 3

        assert 3 <= customer["rfm_score"] <= 9

        assert customer["rfm_segment"] in [
            "Lower RFM",
            "Middle RFM",
            "Higher RFM"
        ]

    print("\nRFM Scoring Results:")

    for customer in result:

        print(
            customer["survey_response_id"],
            customer["r_score"],
            customer["f_score"],
            customer["m_score"],
            customer["rfm_score"],
            customer["rfm_segment"]
        )

def test_rfm_missing_values():

    records = [
        {
            "survey_response_id": "C001",
            "rfm_recency": 10,
            "rfm_frequency": 100,
            "rfm_monetary": 5000
        },
        {
            "survey_response_id": "C002",
            "rfm_recency": None,
            "rfm_frequency": None,
            "rfm_monetary": None
        },
        {
            "survey_response_id": "C003",
            "rfm_recency": 60,
            "rfm_frequency": 20,
            "rfm_monetary": 1000
        }
    ]

    result = calculate_rfm_scores(records)

    assert len(result) == 3

    missing_customer = result[1]

    assert missing_customer["survey_response_id"] == "C002"
    assert missing_customer["r_score"] is None
    assert missing_customer["f_score"] is None
    assert missing_customer["m_score"] is None
    assert missing_customer["rfm_score"] is None
    assert missing_customer["rfm_segment"] is None

    print("Missing RFM values handled correctly.")

