import pygame
from .state import *
from .battle_state import BattleState

class PauseState(State):

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                self.game.pop_state()
            if event.key == pygame.K_SPACE:
                self.game.push_state(BattleState(self.game))

    def draw(self, screen):
        overlay = pygame.Surface((800, 600), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))  # Preto com opacidade
        screen.blit(overlay, (0, 0))

        font = pygame.font.SysFont(None, 48)
        text = font.render(
            "JOGO PAUSADO - Pressione ENTER para voltar", True, (255, 255, 255)
        )
        
        screen.blit(text, (100, 260))