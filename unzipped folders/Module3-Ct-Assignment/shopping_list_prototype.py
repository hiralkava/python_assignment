
# shopping_list_prototype.py

# List of app screens
screens = [
    "Home Screen",
    "Add Item Screen",
    "View List Screen",
    "Edit/Delete Screen",
    "Settings Screen"
]

# Navigation flow based on prototype
navigation_flow = {
    "Home Screen": [
        "Add Item Screen",
        "View List Screen",
        "Settings Screen"
    ],

    "Add Item Screen": [
        "View List Screen",
        "Home Screen"
    ],

    "View List Screen": [
        "Edit/Delete Screen",
        "Home Screen"
    ],

    "Edit/Delete Screen": [
        "View List Screen"
    ],

    "Settings Screen": [
        "Home Screen"
    ]
}

# Screen descriptions
screen_descriptions = {
    "Home Screen": "Main menu of the shopping list app.",
    
    "Add Item Screen": "Allows users to enter new shopping items and quantities.",
    
    "View List Screen": "Displays all shopping list items.",
    
    "Edit/Delete Screen": "Allows users to edit or remove existing items.",
    
    "Settings Screen": "Displays app settings and application information."
}

# Print all screens
print("Screens:")
for screen in screens:
    print("-", screen)

# Print total number of screens
print("\nTotal Screens:", len(screens))

# Print navigation flow
print("\nNavigation Flow:")
for screen, destinations in navigation_flow.items():
    for destination in destinations:
        print(f"{screen} → {destination}")

# Print descriptions
print("\nScreen Descriptions:")
for screen, description in screen_descriptions.items():
    print(f"{screen}: {description}")