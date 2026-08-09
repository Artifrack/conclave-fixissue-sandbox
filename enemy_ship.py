import math

class EnemyShip:
    def __init__(self, x, y, patrol_path):
        self.x = x
        self.y = y
        self.patrol_path = patrol_path
        self.current_waypoint_index = 0
        self.state = "patrol"
        self.speed = 150.0
        self.detection_radius = 300.0
        self.angle = 0.0
        self.velocity_x = 0.0
        self.velocity_y = 0.0
        
        # Combat attributes
        self.health = 100
        self.active = True

    def update(self, dt, player_pos=None):
        if self.state == "patrol":
            self._update_patrol(dt)
        elif self.state == "pursuit":
            if player_pos:
                self._update_pursuit(dt, player_pos)
            else:
                self.state = "patrol"
                self._update_patrol(dt)

    def _update_patrol(self, dt):
        if not self.patrol_path:
            return
        target = self.patrol_path[self.current_waypoint_index]
        dx = target[0] - self.x
        dy = target[1] - self.y
        dist = math.hypot(dx, dy)

        if dist < 5.0:
            # Arriving at (or already starting at) the current waypoint
            # shouldn't waste this whole frame doing nothing -- advance
            # to the next waypoint and keep moving toward it within the
            # same update() call, rather than returning early and only
            # picking up real movement on the *next* call.
            self.current_waypoint_index = (self.current_waypoint_index + 1) % len(self.patrol_path)
            target = self.patrol_path[self.current_waypoint_index]
            dx = target[0] - self.x
            dy = target[1] - self.y
            dist = math.hypot(dx, dy)
            if dist < 5.0:
                return  # the next waypoint is also already reached (degenerate patrol path)

        self.angle = math.atan2(dy, dx)
        self.velocity_x = math.cos(self.angle) * self.speed
        self.velocity_y = math.sin(self.angle) * self.speed
        
        self.x += self.velocity_x * dt
        self.y += self.velocity_y * dt

    def _update_pursuit(self, dt, player_pos):
        dx = player_pos[0] - self.x
        dy = player_pos[1] - self.y
        dist = math.hypot(dx, dy)
        
        self.angle = math.atan2(dy, dx)
        self.velocity_x = math.cos(self.angle) * self.speed
        self.velocity_y = math.sin(self.angle) * self.speed
        
        self.x += self.velocity_x * dt
        self.y += self.velocity_y * dt

    def check_proximity(self, player_pos):
        dx = player_pos[0] - self.x
        dy = player_pos[1] - self.y
        dist = math.hypot(dx, dy)
        return dist <= self.detection_radius

    def get_state(self):
        return self.state
