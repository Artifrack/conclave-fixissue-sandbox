class GameStateManager:
    def __init__(self):
        self.enemies_defeated = 0
        self.player_health = 100
        self.score = 0
        self.game_state = 'playing'  # 'playing', 'victory', 'game_over'

    def update_health(self, amount):
        self.player_health = max(0, self.player_health + amount)
        if self.player_health <= 0:
            self.game_state = 'game_over'

    def increment_defeated(self):
        self.enemies_defeated += 1
        if self.enemies_defeated >= 10:
            self.game_state = 'victory'

    def add_score(self, amount):
        self.score += amount

    def check_victory(self):
        return self.game_state == 'victory'

    def check_game_over(self):
        return self.game_state == 'game_over'

    def restart(self):
        self.enemies_defeated = 0
        self.player_health = 100
        self.game_state = 'playing'
        # Score persists across restarts as per requirements
