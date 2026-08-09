import pygame


class HUD:
    def __init__(self, screen, font_size=24):
        self.screen = screen
        self.font = pygame.font.SysFont("arial", font_size)
        self.health = 100
        self.score = 0
        self.health_color = (255, 0, 0)
        self.score_color = (255, 255, 255)
        self.padding = 10

    def update_health(self, new_health):
        self.health = max(0, min(100, new_health))

    def update_score(self, new_score):
        self.score = new_score

    def render(self):
        # Render health in top-left
        health_text = self.font.render(f"Health: {self.health}", True, self.health_color)
        self.screen.blit(health_text, (self.padding, self.padding))

        # Render score in top-right
        score_text = self.font.render(f"Score: {self.score}", True, self.score_color)
        score_rect = score_text.get_rect(topright=(self.screen.get_width() - self.padding, self.padding))
        self.screen.blit(score_text, score_rect)
