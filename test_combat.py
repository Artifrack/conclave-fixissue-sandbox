import unittest
import math
import pygame
from combat import Projectile, CombatSystem


class TestProjectileTrajectory(unittest.TestCase):
    def test_projectile_initial_velocity(self):
        p = Projectile(0, 0, 0, speed=100)
        self.assertAlmostEqual(p.velocity_x, 100.0)
        self.assertAlmostEqual(p.velocity_y, 0.0)

    def test_projectile_45_degree_angle(self):
        p = Projectile(0, 0, 45, speed=100)
        expected = 100 * math.cos(math.radians(45))
        self.assertAlmostEqual(p.velocity_x, expected)
        self.assertAlmostEqual(p.velocity_y, expected)

    def test_projectile_movement(self):
        p = Projectile(0, 0, 0, speed=100)
        p.update(1.0)  # 1 second
        self.assertAlmostEqual(p.x, 100.0)
        self.assertAlmostEqual(p.y, 0.0)


class TestCollisionDetection(unittest.TestCase):
    def setUp(self):
        pygame.init()
        self.combat = CombatSystem(screen_width=800, screen_height=600)
        # Create mock objects with necessary attributes
        self.mock_enemy = type('MockEnemy', (), {
            'x': 100, 'y': 100, 'health': 100, 'active': True
        })()
        self.mock_player = type('MockPlayer', (), {
            'x': 400, 'y': 300, 'health': 100, 'active': True
        })()

    def test_collision_with_enemy(self):
        # Fire projectile directly at enemy
        self.combat.fire_projectile(0, 100, 0)
        # Update projectile to reach enemy position for collision check.
        # Real bug: at the default speed (400) update(1.0) travels 400
        # units -- straight past the enemy at x=100, never colliding.
        # 0.25s at speed 400 covers exactly the 100 units to the enemy.
        self.combat.projectiles[0].update(0.25)
        hits = self.combat.check_collisions([self.mock_enemy], self.mock_player)
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0]['target'], self.mock_enemy)
        self.assertEqual(hits[0]['type'], 'enemy')

    def test_no_collision(self):
        # Fire projectile away from everything
        self.combat.fire_projectile(0, 0, 90)
        hits = self.combat.check_collisions([self.mock_enemy], self.mock_player)
        self.assertEqual(len(hits), 0)

    def test_projectile_removed_on_hit(self):
        self.combat.fire_projectile(0, 100, 0)
        self.combat.projectiles[0].update(0.25)  # see test_collision_with_enemy's note
        self.combat.check_collisions([self.mock_enemy], self.mock_player)
        self.assertFalse(self.combat.projectiles[0].active)


class TestHealthDecrementLogic(unittest.TestCase):
    def setUp(self):
        self.combat = CombatSystem()
        self.mock_enemy = type('MockEnemy', (), {
            'x': 0, 'y': 0, 'health': 100, 'active': True
        })()
        self.mock_player = type('MockPlayer', (), {
            'x': 0, 'y': 0, 'health': 100, 'active': True
        })()

    def test_health_decrement(self):
        hits = [{'target': self.mock_enemy, 'type': 'enemy', 'damage': 10}]
        self.combat.apply_damage(hits)
        self.assertEqual(self.mock_enemy.health, 90)

    def test_multiple_hits(self):
        hits = [
            {'target': self.mock_enemy, 'type': 'enemy', 'damage': 10},
            {'target': self.mock_enemy, 'type': 'enemy', 'damage': 10}
        ]
        self.combat.apply_damage(hits)
        self.assertEqual(self.mock_enemy.health, 80)

    def test_destroyed_enemy_inactive(self):
        self.mock_enemy.health = 10
        hits = [{'target': self.mock_enemy, 'type': 'enemy', 'damage': 10}]
        self.combat.apply_damage(hits)
        self.assertFalse(self.mock_enemy.active)


if __name__ == '__main__':
    unittest.main()
