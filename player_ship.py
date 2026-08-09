import math

class PlayerShip:
    def __init__(self, x=0.0, y=0.0, angle=0.0):
        self.x = x
        self.y = y
        self.angle = angle  # in radians
        self.velocity = 0.0
        self.angular_velocity = 0.0
        
        # Physics constants
        self.acceleration = 100.0  # pixels/sec^2
        self.max_speed = 300.0     # pixels/sec
        self.drag_rate = 0.05      # velocity decay per second
        self.turn_speed = 3.0      # radians/sec^2
        self.max_angular_velocity = 4.0 # radians/sec
        
        # Combat attributes
        self.health = 100
        self.active = True

    def update(self, dt, keys):
        # Handle turning
        if keys.get('left') or keys.get('a'):
            self.angular_velocity -= self.turn_speed * dt
        if keys.get('right') or keys.get('d'):
            self.angular_velocity += self.turn_speed * dt
            
        # Clamp angular velocity
        self.angular_velocity = max(-self.max_angular_velocity, min(self.max_angular_velocity, self.angular_velocity))
        
        # Update angle
        self.angle += self.angular_velocity * dt
        
        # Handle forward/backward movement
        if keys.get('up') or keys.get('w'):
            self.velocity += self.acceleration * dt
        if keys.get('down') or keys.get('s'):
            self.velocity -= self.acceleration * dt
            
        # Clamp velocity
        self.velocity = max(-self.max_speed / 2, min(self.max_speed, self.velocity))
        
        # Apply drag
        self.velocity *= max(0.0, 1 - self.drag_rate * dt)
        
        # Update position
        self.x += math.cos(self.angle) * self.velocity * dt
        self.y += math.sin(self.angle) * self.velocity * dt

    def get_movement_vector(self):
        return (math.cos(self.angle) * self.velocity, math.sin(self.angle) * self.velocity)

    def get_turning_radius(self):
        if abs(self.velocity) < 0.01:
            return 0.0
        if abs(self.angular_velocity) < 0.01:
            return float('inf')
        return abs(self.velocity / self.angular_velocity)
