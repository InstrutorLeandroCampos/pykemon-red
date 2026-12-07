import pygame
from .state import *
from .pause_state import *

class GameState(State):

    def __init__(self, game):
        super().__init__(game)
        

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
            self.game.push_state(PauseState(self.game))


    def draw(self, screen):
        screen.fill((20,20,40))
        pygame.draw.rect(screen, (0,255,128), (380, 40, 40, 40))