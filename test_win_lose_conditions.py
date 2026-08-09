import unittest
from win_lose_conditions import GameStateManager

class TestWinLoseConditions(unittest.TestCase):
    def setUp(self):
        self.manager = GameStateManager()

    def test_victory_condition_detection(self):
        for _ in range(10):
            self.manager.increment_defeated()
        self.assertTrue(self.manager.check_victory())

    def test_game_over_condition_detection(self):
        self.manager.update_health(-100)
        self.assertTrue(self.manager.check_game_over())

    def test_restart_functionality(self):
        self.manager.enemies_defeated = 10
        self.manager.player_health = 0
        self.manager.score = 50
        self.manager.restart()
        self.assertEqual(self.manager.enemies_defeated, 0)
        self.assertEqual(self.manager.player_health, 100)
        self.assertEqual(self.manager.game_state, 'playing')
        self.assertEqual(self.manager.score, 50)

if __name__ == '__main__':
    unittest.main()
