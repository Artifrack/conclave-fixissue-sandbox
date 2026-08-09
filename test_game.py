import unittest
from collections import defaultdict
from unittest.mock import patch, MagicMock
import pygame
import sys


class TestGameSetup(unittest.TestCase):
    @patch('pygame.init')
    @patch('pygame.display.set_mode')
    @patch('pygame.display.set_caption')
    @patch('pygame.time.Clock')
    def test_window_creation(self, mock_clock, mock_caption, mock_set_mode, mock_init):
        from game import init_game
        mock_screen = MagicMock()
        mock_set_mode.return_value = mock_screen
        mock_clock_instance = MagicMock()
        # Real gap: game.py now computes dt = clock.tick(60) / 1000.0 (added
        # in the Combat Mechanics section, to drive real physics), but this
        # mock never used to need a real return value here since the
        # original code only called tick() for its side effect. Without a
        # real number, dt becomes a MagicMock and breaks real arithmetic
        # deeper in player.update() -- 16ms is a plausible real frame time.
        mock_clock_instance.tick.return_value = 16
        mock_clock.return_value = mock_clock_instance

        screen, clock = init_game()

        mock_init.assert_called_once()
        mock_set_mode.assert_called_once_with((800, 600))
        mock_caption.assert_called_once_with("Space Game")
        self.assertEqual(screen, mock_screen)
        self.assertEqual(clock, mock_clock_instance)

    @patch('pygame.key.get_pressed')
    @patch('pygame.init')
    @patch('pygame.display.set_mode')
    @patch('pygame.display.set_caption')
    @patch('pygame.time.Clock')
    def test_frame_rate_consistency(self, mock_clock, mock_caption, mock_set_mode, mock_init, mock_get_pressed):
        from game import run_game
        mock_screen = MagicMock()
        mock_set_mode.return_value = mock_screen
        mock_clock_instance = MagicMock()
        # Real gap: game.py now computes dt = clock.tick(60) / 1000.0 (added
        # in the Combat Mechanics section, to drive real physics), but this
        # mock never used to need a real return value here since the
        # original code only called tick() for its side effect. Without a
        # real number, dt becomes a MagicMock and breaks real arithmetic
        # deeper in player.update() -- 16ms is a plausible real frame time.
        mock_clock_instance.tick.return_value = 16
        mock_clock.return_value = mock_clock_instance
        # Real gap: run_game() now calls the real pygame.key.get_pressed()
        # (added in the same section, to read player input), which needs a
        # genuinely initialized SDL video system -- but pygame.init() itself
        # is mocked here, so it never really initializes. defaultdict(bool)
        # supports the same key_dict[key_constant] indexing run_game() uses,
        # defaulting every key to "not pressed" with no real SDL call at all.
        mock_get_pressed.return_value = defaultdict(bool)

        with patch('pygame.event.get') as mock_event_get:
            mock_event_get.return_value = [MagicMock(type=pygame.QUIT)]
            with patch('pygame.display.flip'):
                with patch('pygame.quit'):
                    with patch('sys.exit'):
                        with patch('pygame.draw.circle'), patch('pygame.font.SysFont'), patch('pygame.draw.polygon'):
                            # pygame.font.SysFont is real, uninitialized SDL
                            # font state too (added in the Win/Lose Conditions
                            # section's HUD rendering) -- same underlying
                            # cause as pygame.key.get_pressed above, mocked
                            # the same way rather than truly calling into SDL.
                            # pygame.draw.polygon (PlayerShip.draw(), wired
                            # into the render loop as part of this same fix
                            # pass) needs a real Surface, not the MagicMock
                            # screen this test uses -- same class of gap,
                            # same fix.
                            run_game()
                        mock_clock_instance.tick.assert_called_with(60)

    @patch('pygame.key.get_pressed')
    @patch('pygame.init')
    @patch('pygame.display.set_mode')
    @patch('pygame.display.set_caption')
    @patch('pygame.time.Clock')
    def test_event_loop_handling(self, mock_clock, mock_caption, mock_set_mode, mock_init, mock_get_pressed):
        from game import run_game
        mock_screen = MagicMock()
        mock_set_mode.return_value = mock_screen
        mock_clock_instance = MagicMock()
        # Real gap: game.py now computes dt = clock.tick(60) / 1000.0 (added
        # in the Combat Mechanics section, to drive real physics), but this
        # mock never used to need a real return value here since the
        # original code only called tick() for its side effect. Without a
        # real number, dt becomes a MagicMock and breaks real arithmetic
        # deeper in player.update() -- 16ms is a plausible real frame time.
        mock_clock_instance.tick.return_value = 16
        mock_clock.return_value = mock_clock_instance
        # See test_frame_rate_consistency's note on why this is needed now.
        mock_get_pressed.return_value = defaultdict(bool)

        quit_event = MagicMock(type=pygame.QUIT)
        with patch('pygame.event.get') as mock_event_get:
            mock_event_get.return_value = [quit_event]
            with patch('pygame.display.flip'):
                with patch('pygame.quit'):
                    with patch('sys.exit'):
                        with patch('pygame.draw.circle'), patch('pygame.font.SysFont'), patch('pygame.draw.polygon'):
                            run_game()
                        self.assertFalse(mock_clock_instance.tick.call_count == 0)


if __name__ == '__main__':
    unittest.main()
