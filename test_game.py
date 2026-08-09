import unittest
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
        mock_clock.return_value = mock_clock_instance

        screen, clock = init_game()

        mock_init.assert_called_once()
        mock_set_mode.assert_called_once_with((800, 600))
        mock_caption.assert_called_once_with("Space Game")
        self.assertEqual(screen, mock_screen)
        self.assertEqual(clock, mock_clock_instance)

    @patch('pygame.init')
    @patch('pygame.display.set_mode')
    @patch('pygame.display.set_caption')
    @patch('pygame.time.Clock')
    def test_frame_rate_consistency(self, mock_clock, mock_caption, mock_set_mode, mock_init):
        from game import run_game
        mock_screen = MagicMock()
        mock_set_mode.return_value = mock_screen
        mock_clock_instance = MagicMock()
        mock_clock.return_value = mock_clock_instance

        with patch('pygame.event.get') as mock_event_get:
            mock_event_get.return_value = [MagicMock(type=pygame.QUIT)]
            with patch('pygame.display.flip'):
                with patch('pygame.quit'):
                    with patch('sys.exit'):
                        run_game()
                        mock_clock_instance.tick.assert_called_with(60)

    @patch('pygame.init')
    @patch('pygame.display.set_mode')
    @patch('pygame.display.set_caption')
    @patch('pygame.time.Clock')
    def test_event_loop_handling(self, mock_clock, mock_caption, mock_set_mode, mock_init):
        from game import run_game
        mock_screen = MagicMock()
        mock_set_mode.return_value = mock_screen
        mock_clock_instance = MagicMock()
        mock_clock.return_value = mock_clock_instance

        quit_event = MagicMock(type=pygame.QUIT)
        with patch('pygame.event.get') as mock_event_get:
            mock_event_get.return_value = [quit_event]
            with patch('pygame.display.flip'):
                with patch('pygame.quit'):
                    with patch('sys.exit'):
                        run_game()
                        self.assertFalse(mock_clock_instance.tick.call_count == 0)


if __name__ == '__main__':
    unittest.main()
