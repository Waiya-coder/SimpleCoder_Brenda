import sys

class Room:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.exits = {}

    def set_exit(self, direction, room):
        self.exits[direction] = room

def create_game():
    # Create rooms
    hall = Room("Great Hall", "A large, echoing hall with stone walls and flickering torches.")
    kitchen = Room("Kitchen", "A room filled with the smell of old spices and copper pots.")
    library = Room("Library", "Shelves of dusty books reach up into the shadows.")
    garden = Room("Garden", "A peaceful walled garden under a starry sky.")

    # Connect rooms
    hall.set_exit("north", kitchen)
    hall.set_exit("east", library)
    kitchen.set_exit("south", hall)
    library.set_exit("west", hall)
    library.set_exit("north", garden)
    garden.set_exit("south", library)

    return hall

def play():
    current_room = create_game()
    print("Welcome to the Text Adventure!")
    print("Type 'go [direction]' to move (e.g., 'go north') or 'quit' to exit.")

    while True:
        print(f"\n--- {current_room.name} ---")
        print(current_room.description)
        
        exits_str = ", ".join(current_room.exits.keys())
        print(f"Exits: {exits_str}")

        command = input("> ").lower().split()

        if not command:
            continue

        if command[0] == "quit":
            print("Thanks for playing!")
            break
        elif command[0] == "go":
            if len(command) > 1:
                direction = command[1]
                if direction in current_room.exits:
                    current_room = current_room.exits[direction]
                else:
                    print(f"You can't go {direction}!")
            else:
                print("Go where?")
        else:
            print("Invalid command. Try 'go [direction]' or 'quit'.")

if __name__ == "__main__":
    play()
