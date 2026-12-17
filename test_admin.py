
from controllers.admin_controller import AdminController

admin = AdminController()

statistics = admin.get_dashboard_statistics()

if statistics:
    print("\nADMIN DASHBOARD STATISTICS")
    print("--------------------------")

    for key, value in statistics.items():
        print(f"{key}: {value}")

else:
    print("Could not retrieve dashboard statistics.")
