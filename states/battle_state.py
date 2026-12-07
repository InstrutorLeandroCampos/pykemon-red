import pygame
from .state import State

class BattleState(State):

    def __init__(self, game):
        super().__init__(game)
        self.current_opponent = None

        print("Startando evento de batalha")
        self.game.event_bus.subscribe(
            "WILD_BATTLE_TRIGGERED", self.on_wild_battle
        )

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            self.game.event_bus.publish("WILD_BATTLE_TRIGGERED", {"pokemon":"mew", "level":100})

    def on_wild_battle(self, data):
        self.current_opponent = data["pokemon"]
        print(f"A batalha foi iniciada contra um {self.current_opponent} de nível {data['level']}")

    def __del__(self):
        self.game.event_bus.unsubscribe(
            "WILD_BATTLE_TRIGGERED", self.on_wild_battle
        )