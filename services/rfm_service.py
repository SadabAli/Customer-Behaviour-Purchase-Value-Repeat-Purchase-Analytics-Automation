
"""
Purpose:
Calculates RFM scores and customer segments.

Uses the original project's percentile-ranking method.
Customers without qualifying RFM data retain empty scores.
"""

import pandas as pd


def calculate_rfm_scores(records):
    """
    Calculates Recency, Frequency and Monetary scores.

    Customers with missing RFM metrics are retained
    without assigning artificial scores.
    """

    if not records:
        return []

    rfm = pd.DataFrame(records).copy()

    # Initialise score columns with missing values
    score_columns = [
        "r_score",
        "f_score",
        "m_score",
        "rfm_score",
        "rfm_segment"
    ]

    for column in score_columns:
        rfm[column] = None

    # Identify customers with complete RFM metrics
    valid_mask = (
        rfm["rfm_recency"].notna()
        & rfm["rfm_frequency"].notna()
        & rfm["rfm_monetary"].notna()
    )

    valid_rfm = rfm.loc[valid_mask].copy()

    # Calculate scores only for eligible customers
    if not valid_rfm.empty:

        # 1. Recency Score
        valid_rfm["r_score"] = pd.cut(
            valid_rfm["rfm_recency"].rank(
                pct=True,
                ascending=False
            ),
            bins=[0, 1/3, 2/3, 1],
            labels=[1, 2, 3],
            include_lowest=True
        ).astype(int)

        # 2. Frequency Score
        valid_rfm["f_score"] = pd.cut(
            valid_rfm["rfm_frequency"].rank(pct=True),
            bins=[0, 1/3, 2/3, 1],
            labels=[1, 2, 3],
            include_lowest=True
        ).astype(int)

        # 3. Monetary Score
        valid_rfm["m_score"] = pd.cut(
            valid_rfm["rfm_monetary"].rank(pct=True),
            bins=[0, 1/3, 2/3, 1],
            labels=[1, 2, 3],
            include_lowest=True
        ).astype(int)

        # 4. Combined RFM Score
        valid_rfm["rfm_score"] = (
            valid_rfm["r_score"]
            + valid_rfm["f_score"]
            + valid_rfm["m_score"]
        )

        # 5. Customer Segments
        valid_rfm["rfm_segment"] = pd.cut(
            valid_rfm["rfm_score"],
            bins=[2, 4, 6, 9],
            labels=[
                "Lower RFM",
                "Middle RFM",
                "Higher RFM"
            ]
        ).astype(str)

        # Copy calculated scores back to the full dataset
        rfm.loc[valid_mask, score_columns] = (
            valid_rfm[score_columns].values
        )

    # Convert missing values into Python None
    rfm = rfm.astype(object)
    rfm = rfm.where(pd.notna(rfm), None)

    return rfm.to_dict(orient="records")
