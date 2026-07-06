current_screen = "MAIN_MENU"

def show_menu():
    print("Showing Menu Options...")
    return "PLAYING"

if current_screen == "MAIN_MENU":
    current_screen = show_menu()

print(f"Next screen state will be: {current_screen}")