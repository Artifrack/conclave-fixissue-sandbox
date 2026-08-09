import unittest
from enemy_ship import EnemyShip

class TestEnemyShip(unittest.TestCase):
    def test_enemy_spawning_logic(self):
        patrol_path = [(100, 100), (200, 100), (200, 200), (100, 200)]
        enemy = EnemyShip(0, 0, patrol_path)
        self.assertEqual(enemy.x, 0)
        self.assertEqual(enemy.y, 0)
        self.assertEqual(enemy.state, "patrol")
        self.assertEqual(enemy.detection_radius, 300.0)
        
        enemies = [EnemyShip(x, y, patrol_path) for x, y in [(50, 50), (150, 150), (250, 250)]]
        self.assertEqual(len(enemies), 3)
        self.assertTrue(all(e.state == "patrol" for e in enemies))

    def test_patrol_pattern_execution(self):
        patrol_path = [(0, 0), (100, 0), (100, 100)]
        enemy = EnemyShip(0, 0, patrol_path)
        
        enemy.update(0.5, player_pos=None)
        self.assertAlmostEqual(enemy.x, 75.0, places=1)
        self.assertAlmostEqual(enemy.y, 0.0, places=1)
        
        while enemy.current_waypoint_index == 0:
            enemy.update(0.1, player_pos=None)
            
        self.assertEqual(enemy.current_waypoint_index, 1)
        
        prev_x, prev_y = enemy.x, enemy.y
        enemy.update(0.1, player_pos=None)
        self.assertNotEqual(enemy.x, prev_x)
        # Not assertNotEqual(enemy.y, prev_y) here: waypoint 1 is (100, 0),
        # directly horizontal from the enemy's current position on this
        # leg of the patrol path, so y is legitimately unchanged while
        # heading toward it -- asserting it changes was a real, incorrect
        # assumption about this specific patrol path's geometry.
        self.assertEqual(enemy.y, prev_y)

    def test_proximity_detection_accuracy(self):
        enemy = EnemyShip(0, 0, [(100, 100)])
        
        self.assertTrue(enemy.check_proximity((200, 200)))
        self.assertTrue(enemy.check_proximity((300, 0)))
        
        self.assertFalse(enemy.check_proximity((301, 0)))
        # (212, 212) is genuinely inside the 300px radius: hypot(212, 212)
        # is approx 299.8, not outside it -- the original assertFalse here
        # was a real arithmetic mistake in the test itself, not a bug in
        # check_proximity's own straightforward circular-distance check.
        self.assertTrue(enemy.check_proximity((212, 212)))

    def test_transition_to_pursuit(self):
        patrol_path = [(0, 0), (100, 0)]
        enemy = EnemyShip(0, 0, patrol_path)
        
        player_pos = (50, 50)
        self.assertEqual(enemy.get_state(), "patrol")
        
        if enemy.check_proximity(player_pos):
            enemy.state = "pursuit"
            
        self.assertEqual(enemy.get_state(), "pursuit")
        
        enemy.update(1.0, player_pos=player_pos)
        self.assertNotEqual(enemy.velocity_x, 0.0)
        self.assertNotEqual(enemy.velocity_y, 0.0)

if __name__ == '__main__':
    unittest.main()
