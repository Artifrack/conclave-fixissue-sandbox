import math
import pygame
import sys
from player_ship import PlayerShip
from enemy_ship import EnemyShip
from combat import CombatSystem


def init_game():
    """Initialize Pygame and create the game window."""
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Space Game")
    clock = pygame.time.Clock()
    return screen, clock


def run_game():
    """Run the main game loop."""
    screen, clock = init_game()
    running = True

    player = PlayerShip(x=400, y=300)
    enemies = [EnemyShip(x=100, y=100, patrol_path=[(200, 100), (200, 200)])]
    combat = CombatSystem(screen_width=800, screen_height=600)

    while running:
        dt = clock.tick(60) / 1000.0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        keys = pygame.key.get_pressed()
        
        # Map pygame key constants to their pressed state
        key_dict = {getattr(pygame, k): keys[getattr(pygame, k)] for k in dir(pygame) if k.startswith('K_')}
        
        # Update player
        player.update(dt, key_dict)
        
        # Handle firing
        if key_dict.get(pygame.K_SPACE, False):
            # Convert radians to degrees for Projectile
            angle_degrees = math.degrees(player.angle)
            combat.fire_projectile(player.x, player.y, angle_degrees)
            
        # Update enemies
        for enemy in enemies:
            if enemy.active:
                enemy.update(dt, (player.x, player.y))
                if enemy.check_proximity((player.x, player.y)):
                    enemy.state = "pursuit"
                else:
                    enemy.state = "patrol"

        # Update combat
        combat.update(dt)
        hits = combat.check_collisions(enemies, player)
        combat.apply_damage(hits)
        
        # Remove destroyed enemies
        enemies = [e for e in enemies if e.active]

        # Clear screen
        screen.fill((0, 0, 0))
        
        # Render player
        pygame.draw.circle(screen, (0, 255, 0), (int(player.x), int(player.y)), 20)
        
        # Render enemies
        for enemy in enemies:
            pygame.draw.circle(screen, (255, 0, 0), (int(enemy.x), int(enemy.y)), 20)
            
        # Render projectiles
        for p in combat.projectiles:
            pygame.draw.circle(screen, (255, 255, 0), (int(p.x), int(p.y)), 5)

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    run_game()
