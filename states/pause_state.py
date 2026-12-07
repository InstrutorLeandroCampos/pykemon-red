import pygame
from .state import *

class PauseState(State):

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
            self.game.pop_state()

    def draw(self, screen):
        overlay = pygame.Surface((800, 600), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))  # Preto com opacidade
        screen.blit(overlay, (0, 0))

        font = pygame.font.SysFont(None, 48)
        text = font.render(
            "JOGO PAUSADO - Pressione ENTER para voltar", True, (255, 255, 255)
        )
        
        screen.blit(text, (100, 260))