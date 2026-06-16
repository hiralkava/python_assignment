# shopping_list_prototype.py

# Centralized screen configuration
screens = {
    "Home Screen": {
        "description": "Main menu of the shopping list app.",
        "destinations": [
            "Add Item Screen",
            "View List Screen",
            "Settings Screen"
        ]
    },

    "Add Item Screen": {
        "description": "Allows users to enter new shopping items and quantities.",
        "destinations": [
            "View List Screen",
            "Home Screen"
        ]
    },

    "View List Screen": {
        "description": "Displays all shopping list items.",
        "destinations": [
            "Edit/Delete Screen",
            "Home Screen"
        ]
    },

    "Edit/Delete Screen": {
        "description": "Allows users to edit or remove existing items.",
        "destinations": [
            "View List Screen"
        ]
    },

    "Settings Screen": {
        "description": "Displays app settings and application information.",
        "destinations": [
            "Home Screen"
        ]
    }
}


# -----------------------------
# Validation Function
# -----------------------------
def validate_navigation(screen_data):
    """
    Ensures all navigation destinations
    exist in the screen definitions.
    """
    valid_screens = set(screen_data.keys())

    errors = []

    for screen, details in screen_data.items():
        for destination in details["destinations"]:
            if destination not in valid_screens:
                errors.append(
                    f"Invalid destination: "
                    f"'{destination}' referenced from '{screen}'"
                )

    return errors


# -----------------------------
# Validation Check
# -----------------------------
validation_errors = validate_navigation(screens)

if validation_errors:
    print("Navigation Validation Errors:")
    for error in validation_errors:
        print("-", error)
else:
    print("Navigation validation passed.\n")


# -----------------------------
# Print Screen Information
# -----------------------------
print("Screens:")
for screen in screens:
    print("-", screen)

print("\nTotal Screens:", len(screens))


# -----------------------------
# Print Navigation Flow
# -----------------------------
print("\nNavigation Flow:")
for screen, details in screens.items():
    for destination in details["destinations"]:
        print(f"{screen} → {destination}")


# -----------------------------
# Print Descriptions
# -----------------------------
print("\nScreen Descriptions:")
for screen, details in screens.items():
    print(f"{screen}: {details['description']}")