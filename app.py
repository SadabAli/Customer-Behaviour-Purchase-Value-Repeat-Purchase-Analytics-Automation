
"""
Purpose:
Provides the main Streamlit application.

Allows users to:
1. Select an existing customer or create a new customer.
2. Enter new purchase information.
3. Calculate purchase value automatically.
4. Save purchase records into PostgreSQL.
5. Automatically update customer profiles and RFM scores.
6. Retrieve and view existing purchase records.
"""

import streamlit as st
import uuid

from services.purchase_service import (
    insert_purchase,
    fetch_purchase_records,
    fetch_customer_ids
)

from services.customer_profile_service import (
    update_customer_profiles
)


# 1. Page Configuration
st.set_page_config(
    page_title="Customer Purchase Automation System",
    page_icon="🛒",
    layout="wide"
)


# 2. Generate Product Code Once Per Session
if "product_code" not in st.session_state:
    st.session_state.product_code = (
        f"AUTO-{uuid.uuid4().hex[:8].upper()}"
    )


# 3. Application Header
st.title("Customer Purchase Automation System")

st.write(
    "Enter purchase information, save it into "
    "PostgreSQL, and view existing purchase records."
)


# 4. Purchase Management
st.subheader("Purchase Management")

st.info(
    "Use this application to add new purchase records. "
    "All new records will be stored separately from "
    "historical records."
)


# 5. Customer Selection
st.subheader("Customer Selection")

customer_result = fetch_customer_ids()

selected_response_id = None

if customer_result["success"]:

    customer_ids = customer_result["customer_ids"]

    customer_option = st.radio(
        "Choose Customer Type",
        options=[
            "Existing Customer",
            "New Customer"
        ],
        horizontal=True,
        key="customer_type"
    )

    if customer_option == "Existing Customer":

        if customer_ids:

            selected_response_id = st.selectbox(
                "Select Existing Customer ID",
                options=customer_ids
            )

        else:

            st.warning(
                "No existing customers found. "
                "Please select New Customer."
            )

    else:

        if "new_response_id" not in st.session_state:
            st.session_state.new_response_id = (
                f"UI-{uuid.uuid4().hex[:8].upper()}"
            )

        selected_response_id = (
            st.session_state.new_response_id
        )

        st.info(
            f"New Customer ID: {selected_response_id}"
        )

else:

    st.error("Unable to fetch customer IDs.")

    for error in customer_result["errors"]:
        st.write(error)


# 6. Purchase Entry
st.divider()
st.subheader("Add New Purchase")

order_date = st.date_input("Order Date")

col1, col2 = st.columns(2)

with col1:

    unit_price = st.number_input(
        "Purchase Price Per Unit",
        min_value=0.01,
        value=100.00,
        step=1.00
    )

    quantity = st.number_input(
        "Quantity",
        min_value=1,
        value=1,
        step=1
    )

    state = st.text_input("Shipping Address State")

    title = st.text_input("Product Title")


with col2:

    category = st.text_input("Category")

    st.text_input(
        "Survey ResponseID",
        value=selected_response_id or "",
        disabled=True
    )

    st.text_input(
        "ASIN/ISBN (Product Code)",
        value=st.session_state.product_code,
        disabled=True
    )


# 7. Automatic Purchase Value Calculation
purchase_value = unit_price * quantity

st.write(
    f"**Total Purchase Value:** ${purchase_value:,.2f}"
)


# 8. Save Purchase Button
with st.form("purchase_form"):

    submit_button = st.form_submit_button(
        "Save Purchase",
        use_container_width=True
    )


# 9. Save Purchase and Update Customer Profiles
if submit_button:

    if selected_response_id is None:

        st.error(
            "Please select an existing customer "
            "or create a new customer first."
        )

    else:

        purchase_data = {
            "Order Date": order_date,
            "Purchase Price Per Unit": unit_price,
            "Quantity": quantity,
            "Shipping Address State": state,
            "Title": title,
            "ASIN/ISBN (Product Code)": st.session_state.product_code,
            "Category": category,
            "Survey ResponseID": selected_response_id,
            "Purchase Value": purchase_value
        }

        # Step 1: Save Purchase
        result = insert_purchase(purchase_data)

        if result["success"]:

            st.success(
                "Purchase saved successfully in PostgreSQL!"
            )

            st.write(
                f"**Database Record ID:** {result['record_id']}"
            )

            st.write(
                f"**Survey ResponseID:** {selected_response_id}"
            )

            st.write(
                f"**Product Code:** "
                f"{st.session_state.product_code}"
            )

            # Step 2: Automatically Update Customer Profiles
            with st.spinner(
                "Updating customer profiles and RFM scores..."
            ):

                profile_result = update_customer_profiles()

            if profile_result["success"]:

                st.success(
                    "Customer profiles and RFM scores "
                    "updated successfully!"
                )

                st.write(
                    f"**Customer Profiles Processed:** "
                    f"{profile_result['updated_count']}"
                )

            else:

                st.warning(
                    "Purchase was saved successfully, "
                    "but customer profile updates failed."
                )

                for error in profile_result["errors"]:
                    st.write(error)

                st.info(
                    "The saved purchase remains in PostgreSQL. "
                    "Customer profiles can be refreshed again."
                )

        else:

            st.error("Purchase could not be saved.")

            for error in result["errors"]:
                st.write(error)


# 10. View Purchase Records
st.divider()

st.subheader("View Purchase Records")

records_per_page = st.selectbox(
    "Records per page",
    options=[25, 50, 100, 200],
    index=2
)


# Initialise Page Number
if "purchase_page" not in st.session_state:
    st.session_state.purchase_page = 1


# Calculate Offset
offset = (
    st.session_state.purchase_page - 1
) * records_per_page


# Fetch Purchase Records
result = fetch_purchase_records(
    limit=records_per_page,
    offset=offset
)


if result["success"]:

    records = result["records"]

    if records:

        st.success(
            f"Displaying {len(records)} purchase records."
        )

        st.dataframe(
            records,
            use_container_width=True,
            hide_index=True
        )

        # Page Navigation
        col1, col2, col3 = st.columns(3)

        with col1:

            if st.button(
                "Previous",
                disabled=st.session_state.purchase_page == 1
            ):

                st.session_state.purchase_page -= 1
                st.rerun()

        with col2:

            st.write(
                f"Page {st.session_state.purchase_page}"
            )

        with col3:

            if st.button(
                "Next",
                disabled=len(records) < records_per_page
            ):

                st.session_state.purchase_page += 1
                st.rerun()

    else:

        st.info(
            "No purchase records found on this page."
        )

else:

    st.error("Unable to retrieve purchase records.")

    for error in result["errors"]:
        st.write(error)
