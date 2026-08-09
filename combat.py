import math
import pygame


class Projectile:
    def __init__(self, x, y, angle, speed=400.0):
        self.x = x
        self.y = y
        self.speed = speed
        # Convert angle to radians for trigonometric functions
        angle_rad = math.radians(angle)
        self.velocity_x = speed * math.cos(angle_rad)
        self.velocity_y = speed * math.sin(angle_rad)
        self.active = True
        self.radius = 5.0

    def update(self, dt):
        self.x += self.velocity_x * dt
        self.y += self.velocity_y * dt

    def get_rect(self):
        return pygame.Rect(
            self.x - self.radius,
            self.y - self.radius,
            self.radius * 2,
            self.radius * 2
        )


class CombatSystem:
    def __init__(self, screen_width=800, screen_height=600):
        self.projectiles = []
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.damage_per_hit = 10

    def fire_projectile(self, x, y, angle):
        projectile = Projectile(x, y, angle)
        self.projectiles.append(projectile)

    def update(self, dt):
        for p in self.projectiles:
            p.update(dt)
            # Remove projectiles that go off-screen
            if (p.x < -50 or p.x > self.screen_width + 50 or
                p.y < -50 or p.y > self.screen_height + 50):
                p.active = False

        # Clean up inactive projectiles
        self.projectiles = [p for p in self.projectiles if p.active]

    def check_collisions(self, enemies, player):
        hits = []
        for p in self.projectiles:
            if not p.active:
                continue
            
            p_rect = p.get_rect()
            
            # Check collision with enemies
            for enemy in enemies:
                if not enemy.active:
                    continue
                # Simple AABB collision for demonstration
                enemy_rect = pygame.Rect(enemy.x - 20, enemy.y - 20, 40, 40)
                if p_rect.colliderect(enemy_rect):
                    p.active = False
                    hits.append({'target': enemy, 'type': 'enemy', 'damage': self.damage_per_hit})
                    break
            
            # Check collision with player
            if p.active:
                player_rect = pygame.Rect(player.x - 20, player.y - 20, 40, 40)
                if p_rect.colliderect(player_rect):
                    p.active = False
                    hits.append({'target': player, 'type': 'player', 'damage': self.damage_per_hit})
        
        return hits

    def apply_damage(self, hits):
        for hit in hits:
            target = hit['target']
            target.health -= hit['damage']
            if target.health <= 0:
                target.active = False
