# shopping_list_prototype.py
# Simple prototype summary for a mobile shopping list app

screens = [
    "Home",
    "Add Item",
    "View List",
    "Edit/Delete Item",
    "Settings/About"
]

screen_descriptions = {
    "Home": "Main screen where users can view their list, add items, or open settings.",
    "Add Item": "Screen where users enter an item name, quantity, and category.",
    "View List": "Screen where users can see all shopping list items.",
    "Edit/Delete Item": "Screen where users can update or remove items from the list.",
    "Settings/About": "Screen where users can manage app settings and view app information."
}

navigation_flow = [
    "Home → Add Item",
    "Add Item → View List",
    "Home → View List",
    "View List → Edit/Delete Item",
    "Edit/Delete Item → View List",
    "Home → Settings/About",
    "Settings/About → Home"
]

print("Screens:")
for screen in screens:
    print("-", screen)

print("\nTotal Screens:", len(screens))

print("\nScreen Descriptions:")
for screen, description in screen_descriptions.items():
    print(f"{screen}: {description}")

print("\nNavigation Flow:")
for flow in navigation_flow:
    print(flow)