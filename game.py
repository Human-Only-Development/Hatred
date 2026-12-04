from TextGameEngineSDK.engine.engine import *

import sys

world_data: dict[str, dict[str, str | dict[str, str]]] = {
    "start": {
        "description": "You wake up in your room. You see your bed and a desk. There is a door leading out of the room on the west.",
        "connections": {"west": "hallway"},
    },
    "hallway": {
        "description": "You are in the hallway. There are doors leading to other rooms. The front door is to the north.\nYou can go to the living room to the south.\nYour bedroom is to the west.\nThe kitchen is to the east.",
        "connections": {"east": "start", "west": "bedroom", "north": "front door", "south": "living room"},
    },
    "bedroom": {
        "description": "You are in the bedroom. There is a bed and a wardrobe. You can go back to the hallway to the east.",
        "connections": {"east": "hallway"},
    },
    "kitchen": {
        "description": "You are in the kitchen. There is a fridge and a stove. You can go back to the hallway to the west.",
        "connections": {"west": "hallway"},
    },
    "front door": {
        "description": "You are at the front door. You can see the outside world on the west.",
        "connections": {"south": "hallway", "west": "outside"},
        "locked": True,
        "key": "front door key"
    },
    "living room": {
        "description": "You are in the living room. There is a sofa and a TV.",
        "connections": {"north": "hallway"},
        "items": ["front door key"]
    },
    "outside": {
        "description": "You are outside the house. You can see the front door to the east. You can also see the garden to the south, as well as a store to the west.",
        "connections": {"east": "front door", "south": "garden", "west": "store"},
        "items": ["secret key"]
    },
    "garden": {
        "description": "You are in the garden. There are flowers and a small pond. You can go back to the outside to the north.",
        "connections": {"north": "outside"},
        "items": ["store key"]
    },
    "store": {
        "description": "You are in the store. There are shelves with various items. You can go back to the outside to the east.\nYou notice a locked door to the north.\nThe door has a note on it: \"Closer than it seems...\"",
        "connections": {"east": "outside", "north": "locked room"},
        "locked": True,
        "key": "store key"
    },
    "locked room": {
        "description": "You are in a locked room inside the store. There are various valuable items here.",
        "connections": {"south": "store"},
        "locked": True,
        "key": "secret key",
        "end": True
    }
}

def game(Engine: TextGameEngine) -> None:
    Engine.load_world(world_data)
    Engine.main_loop()

def main() -> int:
    Engine: TextGameEngine = TextGameEngine(
        webhook_url=None,
        GAME_ID=None,
        GAME_SECRET=None
    )
    Engine.clearGameScreen()
    play_intro("Human Only Development", "audio/intro.wav")
    Engine.clearGameScreen()
    print("=== HATRED v0.1.0 ===")
    print("1. Play")
    print("2. Quit")
    choice = input("> ")
    if choice == "1":
        Engine.clearGameScreen()
        print("Use WASD to move. Click E to collect all items in a room.")
        input("Press Enter to start the game...")
        game(Engine)
    return 0



if __name__ == "__main__":
    sys.exit(main())