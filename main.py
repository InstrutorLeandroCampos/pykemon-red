import sys
import pygame
from states.game_state import GameState
from systems.event_bus import EventBus

class Game:

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((800, 600))
        pygame.display.set_caption("Pykemon Red")
        
        self.clock = pygame.time.Clock()

        self.event_bus = EventBus()

        self.state_stack = []
        self.push_state(GameState(self))

    def push_state(self, state):
        self.state_stack.append(state)

    def pop_state(self):
        if self.state_stack:
            self.state_stack.pop()

    def run(self):
        while self.state_stack:
            current_state = self.state_stack[-1]

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                current_state.handle_event(event)

            current_state.update()
            current_state.draw(self.screen)
            
            pygame.display.flip()
            self.clock.tick(60)

if __name__ == "__main__":
    game = Game()
    game.run()