
"""
Purpose:
Stores SQL queries used by the application.

Keeps database queries separate from business logic.
"""


# 1. Insert New Purchase Record
INSERT_PURCHASE_QUERY = """
    INSERT INTO amazon_purchases (
        "Order Date",
        "Purchase Price Per Unit",
        "Quantity",
        "Shipping Address State",
        "Title",
        "ASIN/ISBN (Product Code)",
        "Category",
        "Survey ResponseID",
        "Purchase Value",
        record_source
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    RETURNING purchase_record_id;
"""



# 2. Fetch Purchase Records with Pagination
FETCH_PURCHASES_QUERY = """
    SELECT
        purchase_record_id,
        "Order Date",
        "Purchase Price Per Unit",
        "Quantity",
        "Shipping Address State",
        "Title",
        "ASIN/ISBN (Product Code)",
        "Category",
        "Survey ResponseID",
        "Purchase Value",
        record_source
    FROM amazon_purchases
    ORDER BY purchase_record_id DESC
    LIMIT %s OFFSET %s;
"""



# 3. Fetch Existing Customer IDs
FETCH_CUSTOMER_IDS_QUERY = """
    SELECT DISTINCT
        "Survey ResponseID"
    FROM amazon_purchases
    WHERE "Survey ResponseID" IS NOT NULL
      AND TRIM("Survey ResponseID") <> ''
    ORDER BY "Survey ResponseID";
"""


# 4. Fetch Customer Profile Metrics
FETCH_CUSTOMER_PROFILE_METRICS_QUERY = """
    WITH overall_metrics AS (
        SELECT
            "Survey ResponseID" AS survey_response_id,
            COUNT(*) AS purchase_records,
            SUM("Quantity") AS total_quantity,
            SUM("Purchase Value") AS total_purchase_value,
            AVG("Purchase Value") AS avg_purchase_value,
            COUNT(DISTINCT "Order Date") AS distinct_purchase_dates
        FROM amazon_purchases
        WHERE "Survey ResponseID" IS NOT NULL
          AND TRIM("Survey ResponseID") <> ''
        GROUP BY "Survey ResponseID"
    ),

    rfm_source AS (
        SELECT *
        FROM amazon_purchases
        WHERE "Survey ResponseID" IS NOT NULL
          AND TRIM("Survey ResponseID") <> ''
          AND (
              (
                  record_source = 'HISTORICAL'
                  AND "Order Date" < DATE '2023-04-01'
              )
              OR record_source = 'UI_ENTRY'
          )
    ),

    rfm_metrics AS (
        SELECT
            "Survey ResponseID" AS survey_response_id,
            COUNT(*) AS rfm_frequency,
            SUM("Purchase Value") AS rfm_monetary,
            MAX("Order Date") AS last_purchase_date
        FROM rfm_source
        GROUP BY "Survey ResponseID"
    ),

    reference AS (
        SELECT
            MAX("Order Date") + 1 AS rfm_reference_date
        FROM rfm_source
    )

    SELECT
        o.survey_response_id,
        o.purchase_records,
        o.total_quantity,
        o.total_purchase_value,
        o.avg_purchase_value,
        o.distinct_purchase_dates,

        CASE
            WHEN o.distinct_purchase_dates > 1
                THEN 'Multiple-date Purchaser'
            ELSE 'Single-date Purchaser'
        END AS purchase_type,

        CASE
            WHEN r.last_purchase_date IS NOT NULL
                THEN ref.rfm_reference_date - r.last_purchase_date
            ELSE NULL
        END AS rfm_recency,

        r.rfm_frequency,
        r.rfm_monetary,
        ref.rfm_reference_date

    FROM overall_metrics o

    LEFT JOIN rfm_metrics r
        ON o.survey_response_id = r.survey_response_id

    CROSS JOIN reference ref

    ORDER BY o.survey_response_id;
"""


# 5. Insert or Update Customer Profiles
UPSERT_CUSTOMER_PROFILE_QUERY = """
    INSERT INTO customer_profiles (
        survey_response_id,
        purchase_records,
        total_quantity,
        total_purchase_value,
        avg_purchase_value,
        distinct_purchase_dates,
        purchase_type,
        rfm_recency,
        rfm_frequency,
        rfm_monetary,
        r_score,
        f_score,
        m_score,
        rfm_score,
        rfm_segment,
        rfm_reference_date
    )
    VALUES (
        %s, %s, %s, %s, %s, %s, %s, %s,
        %s, %s, %s, %s, %s, %s, %s, %s
    )
    ON CONFLICT (survey_response_id)
    DO UPDATE SET
        purchase_records = EXCLUDED.purchase_records,
        total_quantity = EXCLUDED.total_quantity,
        total_purchase_value = EXCLUDED.total_purchase_value,
        avg_purchase_value = EXCLUDED.avg_purchase_value,
        distinct_purchase_dates = EXCLUDED.distinct_purchase_dates,
        purchase_type = EXCLUDED.purchase_type,
        rfm_recency = EXCLUDED.rfm_recency,
        rfm_frequency = EXCLUDED.rfm_frequency,
        rfm_monetary = EXCLUDED.rfm_monetary,
        r_score = EXCLUDED.r_score,
        f_score = EXCLUDED.f_score,
        m_score = EXCLUDED.m_score,
        rfm_score = EXCLUDED.rfm_score,
        rfm_segment = EXCLUDED.rfm_segment,
        rfm_reference_date = EXCLUDED.rfm_reference_date;
"""
