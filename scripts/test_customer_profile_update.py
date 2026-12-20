"""
Purpose:
Tests customer profile creation and updates
using the actual PostgreSQL database.
"""

from services.customer_profile_service import update_customer_profiles


result = update_customer_profiles()

if result["success"]:
    print("\nCustomer profile update successful.")
    print("Profiles processed:", result["updated_count"])
    print(result["message"])

else:
    print("\nCustomer profile update failed.")

    for error in result["errors"]:
        print(error)