import unittest
from unittest.mock import MagicMock, patch
import pygame

from hud import HUD


class TestHUD(unittest.TestCase):
    def setUp(self):
        pygame.init()
        pygame.font.init()
        self.mock_screen = MagicMock()
        self.mock_screen.get_width.return_value = 800
        self.mock_screen.get_height.return_value = 600
        self.hud = HUD(self.mock_screen, font_size=24)
        # Replace the real font with a mock to avoid 'read-only' attribute errors
        # when patching methods on pygame.font.Font objects.
        self.hud.font = MagicMock()

    def tearDown(self):
        pygame.quit()

    def test_text_rendering_at_different_values(self):
        self.hud.update_health(50)
        self.hud.update_score(150)
        
        with patch.object(self.hud.font, 'render') as mock_render:
            mock_render.return_value = MagicMock()
            self.hud.render()
            
            # Check that render was called with correct strings
            self.assertEqual(mock_render.call_count, 2)
            self.assertEqual(mock_render.call_args_list[0][0][0], "Health: 50")
            self.assertEqual(mock_render.call_args_list[1][0][0], "Score: 150")

    def test_hud_position_during_screen_resizing(self):
        # Simulate screen resize
        self.mock_screen.get_width.return_value = 1024
        self.mock_screen.get_height.return_value = 768

        with patch.object(self.hud.font, 'render') as mock_render:
            mock_health_surface = MagicMock()
            mock_score_surface = MagicMock()
            mock_render.side_effect = [mock_health_surface, mock_score_surface]
            self.hud.render()

            # Score should be positioned at top-right with padding. Assert on
            # the real get_rect(...) call arguments rather than comparing
            # blit()'s second argument directly -- HUD.render() passes the
            # real pygame.Rect that get_rect() returns, and since the font
            # itself is mocked here, that return value is just another
            # MagicMock with no meaningful (x, y) identity to compare
            # against a plain tuple.
            expected_x = 1024 - self.hud.padding
            expected_y = self.hud.padding
            mock_score_surface.get_rect.assert_called_once_with(topright=(expected_x, expected_y))

            # Health should remain at top-left
            health_call = self.mock_screen.blit.call_args_list[0]
            health_pos = health_call[0][1]
            self.assertEqual(health_pos, (self.hud.padding, self.hud.padding))

    def test_value_updates_during_gameplay(self):
        # Initial values
        self.assertEqual(self.hud.health, 100)
        self.assertEqual(self.hud.score, 0)

        # Simulate gameplay updates
        self.hud.update_health(75)
        self.hud.update_score(25)
        self.assertEqual(self.hud.health, 75)
        self.assertEqual(self.hud.score, 25)

        # Simulate taking damage
        self.hud.update_health(50)
        self.assertEqual(self.hud.health, 50)

        # Simulate going out of bounds (should clamp)
        self.hud.update_health(-10)
        self.assertEqual(self.hud.health, 0)
        
        self.hud.update_health(150)
        self.assertEqual(self.hud.health, 100)

        # Simulate score changes
        self.hud.update_score(1000)
        self.assertEqual(self.hud.score, 1000)


if __name__ == '__main__':
    unittest.main()
