class NPC:
    def __init__(self, name, dialogue):
        self.name = name
        self.dialogue = dialogue

    def speak(self):
        for line in self.dialogue:
            print(f"{self.name}: {line}")

class DialogueEngine:
    def __init__(self):
        self.npcs = {}

    def add_npc(self, npc):
        self.npcs[npc.name] = npc

    def remove_npc(self, name):
        if name in self.npcs:
            del self.npcs[name]

    def get_npc(self, name):
        return self.npcs.get(name)

    def start_conversation(self, name):
        npc = self.get_npc(name)
        if npc:
            npc.speak()
        else:
            print("NPC not found")

engine = DialogueEngine()
npc1 = NPC("Guard", ["Hello, how are you?", "I'm doing well, thanks.", "What brings you here?"])
npc2 = NPC("King", ["Welcome to my kingdom.", "I'm glad you're here.", "Let's talk about something."])

engine.add_npc(npc1)
engine.add_npc(npc2)

engine.start_conversation("Guard")
engine.start_conversation("King")

engine.remove_npc("Guard")
engine.start_conversation("Guard") 

class Player:
    def __init__(self, name):
        self.name = name
        self.conversation_history = []

    def speak(self, line):
        self.conversation_history.append(line)
        print(f"{self.name}: {line}")

    def review_conversation(self):
        for line in self.conversation_history:
            print(line)

player = Player("Player")
player.speak("Hello, how are you?")
player.speak("I'm doing well, thanks.")
player.review_conversation()

engine.npcs["King"].speak()
engine.npcs["King"].dialogue.append("I'm glad you're here to help me.")
engine.npcs["King"].speak()

class Item:
    def __init__(self, name, description):
        self.name = name
        self.description = description

    def use(self):
        print(f"You used the {self.name}.")

class Inventory:
    def __init__(self):
        self.items = {}

    def add_item(self, item):
        self.items[item.name] = item

    def remove_item(self, name):
        if name in self.items:
            del self.items[name]

    def get_item(self, name):
        return self.items.get(name)

inventory = Inventory()
item = Item("Key", "A small key")
inventory.add_item(item)
inventory.get_item("Key").use()