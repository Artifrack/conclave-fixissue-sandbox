import math
import pygame
import sys
from player_ship import PlayerShip
from enemy_ship import EnemyShip
from combat import CombatSystem
from win_lose_conditions import GameStateManager


def init_game():
    """Initialize Pygame and create the game window."""
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Space Game")
    clock = pygame.time.Clock()
    return screen, clock


def draw_button(screen, text, rect, color=(100, 100, 100), hover_color=(150, 150, 150)):
    mouse_pos = pygame.mouse.get_pos()
    if rect.collidepoint(mouse_pos):
        pygame.draw.rect(screen, hover_color, rect)
    else:
        pygame.draw.rect(screen, color, rect)
    pygame.draw.rect(screen, (255, 255, 255), rect, 2)
    
    font = pygame.font.SysFont("arial", 24)
    label = font.render(text, True, (255, 255, 255))
    label_rect = label.get_rect(center=rect.center)
    screen.blit(label, label_rect)
    return rect.collidepoint(mouse_pos)


def run_game():
    """Run the main game loop."""
    screen, clock = init_game()
    running = True

    state_manager = GameStateManager()
    player = PlayerShip(x=400, y=300)
    enemies = [EnemyShip(x=100, y=100, patrol_path=[(200, 100), (200, 200)])]
    combat = CombatSystem(screen_width=800, screen_height=600)

    while running:
        dt = clock.tick(60) / 1000.0
        
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if state_manager.game_state in ("victory", "game_over"):
                    restart_rect = pygame.Rect(350, 450, 100, 50)
                    if restart_rect.collidepoint(event.pos):
                        state_manager.restart()
                        player = PlayerShip(x=400, y=300)
                        enemies = [EnemyShip(x=100, y=100, patrol_path=[(200, 100), (200, 200)])]
                        combat = CombatSystem(screen_width=800, screen_height=600)

        keys = pygame.key.get_pressed()
        
        # Map pygame key constants to their pressed state
        key_dict = {getattr(pygame, k): keys[getattr(pygame, k)] for k in dir(pygame) if k.startswith('K_')}
        
        if state_manager.game_state == "playing":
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
            
            # Track defeated enemies and apply damage to state manager
            for hit in hits:
                if hit.get('type') == 'enemy':
                    state_manager.enemies_defeated += 1
                elif hit.get('type') == 'player':
                    state_manager.player_health -= 10 
            
            # Remove destroyed enemies
            enemies = [e for e in enemies if e.active]

            # Check win/lose conditions
            state_manager.check_victory()
            state_manager.check_game_over()

        # Clear screen
        screen.fill((0, 0, 0))
        
        if state_manager.game_state == "playing":
            # Render player as a real directional triangle sprite, not a
            # plain circle -- PlayerShip.draw() was added by the Full Game
            # Integration section but never actually wired into the render
            # loop, so it was genuinely never called until this fix.
            player.draw(screen)

            # Render enemies
            for enemy in enemies:
                pygame.draw.circle(screen, (255, 0, 0), (int(enemy.x), int(enemy.y)), 20)
                
            # Render projectiles
            for p in combat.projectiles:
                pygame.draw.circle(screen, (255, 255, 0), (int(p.x), int(p.y)), 5)
                
            # Render HUD (simplified)
            font = pygame.font.SysFont("arial", 24)
            health_text = font.render(f"Health: {state_manager.player_health}", True, (255, 255, 255))
            score_text = font.render(f"Score: {state_manager.score}", True, (255, 255, 255))
            screen.blit(health_text, (10, 10))
            screen.blit(score_text, (10, 40))
            
        elif state_manager.game_state == "victory":
            font = pygame.font.SysFont("arial", 48)
            text = font.render("Victory!", True, (0, 255, 0))
            text_rect = text.get_rect(center=(400, 200))
            screen.blit(text, text_rect)
            
            score_text = font.render(f"Final Score: {state_manager.score}", True, (255, 255, 255))
            score_rect = score_text.get_rect(center=(400, 280))
            screen.blit(score_text, score_rect)
            
            restart_rect = pygame.Rect(350, 450, 100, 50)
            draw_button(screen, "Restart", restart_rect)
            
        elif state_manager.game_state == "game_over":
            font = pygame.font.SysFont("arial", 48)
            text = font.render("Game Over", True, (255, 0, 0))
            text_rect = text.get_rect(center=(400, 200))
            screen.blit(text, text_rect)
            
            score_text = font.render(f"Final Score: {state_manager.score}", True, (255, 255, 255))
            score_rect = score_text.get_rect(center=(400, 280))
            screen.blit(score_text, score_rect)
            
            restart_rect = pygame.Rect(350, 450, 100, 50)
            draw_button(screen, "Restart", restart_rect)

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    run_game()
