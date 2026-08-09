import unittest
import math
from player_ship import PlayerShip

class TestPlayerShip(unittest.TestCase):
    def test_movement_vector_calculations(self):
        ship = PlayerShip(x=100.0, y=100.0, angle=0.0)
        ship.velocity = 100.0
        
        # Test magnitude
        vec = ship.get_movement_vector()
        magnitude = math.sqrt(vec[0]**2 + vec[1]**2)
        self.assertAlmostEqual(magnitude, 100.0, places=5)
        
        # Test direction at 0 radians
        ship.angle = 0.0
        vec = ship.get_movement_vector()
        self.assertAlmostEqual(vec[0], 100.0, places=5)
        self.assertAlmostEqual(vec[1], 0.0, places=5)
        
        # Test direction at 90 degrees (pi/2)
        ship.angle = math.pi / 2
        vec = ship.get_movement_vector()
        self.assertAlmostEqual(vec[0], 0.0, places=5)
        self.assertAlmostEqual(vec[1], 100.0, places=5)

    def test_turning_radius_implementation(self):
        ship = PlayerShip(x=0.0, y=0.0, angle=0.0)
        ship.velocity = 100.0
        ship.angular_velocity = 2.0
        radius = ship.get_turning_radius()
        expected_radius = 100.0 / 2.0
        self.assertAlmostEqual(radius, expected_radius, places=5)
        
        # Test zero velocity
        ship.velocity = 0.0
        self.assertEqual(ship.get_turning_radius(), 0.0)
        
        # Test zero angular velocity
        ship.velocity = 100.0
        ship.angular_velocity = 0.0
        self.assertEqual(ship.get_turning_radius(), float('inf'))

    def test_input_handling_for_all_movement_keys(self):
        # Test Arrow Keys
        keys = {'up': True, 'down': False, 'left': False, 'right': False, 'w': False, 's': False, 'a': False, 'd': False}
        ship = PlayerShip()
        ship.update(0.016, keys)
        self.assertGreater(ship.velocity, 0.0)
        
        keys = {'up': False, 'down': True, 'left': False, 'right': False, 'w': False, 's': False, 'a': False, 'd': False}
        ship = PlayerShip()
        ship.update(0.016, keys)
        self.assertLess(ship.velocity, 0.0)
        
        keys = {'up': False, 'down': False, 'left': True, 'right': False, 'w': False, 's': False, 'a': False, 'd': False}
        ship = PlayerShip()
        ship.update(0.016, keys)
        self.assertLess(ship.angular_velocity, 0.0)
        
        keys = {'up': False, 'down': False, 'left': False, 'right': True, 'w': False, 's': False, 'a': False, 'd': False}
        ship = PlayerShip()
        ship.update(0.016, keys)
        self.assertGreater(ship.angular_velocity, 0.0)
        
        # Test WASD fallback
        keys = {'up': False, 'down': False, 'left': False, 'right': False, 'w': True, 's': False, 'a': False, 'd': False}
        ship = PlayerShip()
        ship.update(0.016, keys)
        self.assertGreater(ship.velocity, 0.0)
        
        keys = {'up': False, 'down': False, 'left': False, 'right': False, 'w': False, 's': True, 'a': False, 'd': False}
        ship = PlayerShip()
        ship.update(0.016, keys)
        self.assertLess(ship.velocity, 0.0)
        
        keys = {'up': False, 'down': False, 'left': False, 'right': False, 'w': False, 's': False, 'a': True, 'd': False}
        ship = PlayerShip()
        ship.update(0.016, keys)
        self.assertLess(ship.angular_velocity, 0.0)
        
        keys = {'up': False, 'down': False, 'left': False, 'right': False, 'w': False, 's': False, 'a': False, 'd': True}
        ship = PlayerShip()
        ship.update(0.016, keys)
        self.assertGreater(ship.angular_velocity, 0.0)

if __name__ == '__main__':
    unittest.main()
