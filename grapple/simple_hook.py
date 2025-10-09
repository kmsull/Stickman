import pygame
import math

class SimpleGrapplingHook:
    """Simple line-based grappling hook with basic physics
    
    Core features:
    - Single line rope (no segments)
    - Distance constraint to keep player at fixed distance from hook
    - Simple pendulum swing physics
    - Minimal complexity for reliable gameplay
    """
    
    def __init__(self):
        self.active = False
        self.hook_point = None
        self.rope_length = 0
        self.throwing = False
        self.hook_projectile = None
        self.throw_speed = 15  # pixels per frame
        self.throw_direction = pygame.Vector2(0, 0)
    
    def throw(self, player_pos, target_pos):
        """Throw hook toward target position
        
        Args:
            player_pos: pygame.Vector2 - current player position
            target_pos: pygame.Vector2 - mouse cursor position (target)
        """
        if self.active or self.throwing:
            # If already grappling, release it
            self.release()
            return
        
        # Calculate throw direction
        direction = target_pos - player_pos
        if direction.length() > 0:
            self.throw_direction = direction.normalize()
            self.hook_projectile = pygame.Vector2(player_pos)
            self.throwing = True
    
    def update(self, player, platforms):
        """Update hook state - handle projectile movement and collision
        
        Args:
            player: Player object with pos and vel attributes
            platforms: pygame sprite group with platform objects
        
        Returns:
            bool: True if hook just attached this frame
        """
        if not self.throwing:
            return False
        
        # Move hook projectile
        self.hook_projectile += self.throw_direction * self.throw_speed
        
        # Check collision with platforms
        for platform in platforms:
            hook_rect = pygame.Rect(self.hook_projectile.x - 2, self.hook_projectile.y - 2, 4, 4)
            if hook_rect.colliderect(platform.rect):
                # Hook attached!
                self.hook_point = pygame.Vector2(self.hook_projectile)
                self.rope_length = (self.hook_point - player.pos).length()
                self.active = True
                self.throwing = False
                return True
        
        # Check if hook went too far (max range ~1500 pixels)
        distance_traveled = (self.hook_projectile - player.pos).length()
        if distance_traveled > 1500:
            self.throwing = False
            
        return False
    
    def constrain_player(self, player):
        """Keep player at rope_length distance from hook_point
        
        Uses basic distance formula and vector math to maintain circular constraint
        
        Args:
            player: Player object with pos and vel attributes
        """
        if not self.active or self.hook_point is None:
            return
        
        # Calculate distance to hook
        to_hook = self.hook_point - player.pos
        distance = to_hook.length()
        
        # Only constrain if player is beyond rope length
        if distance > self.rope_length:
            # Pull player back to rope length
            direction = to_hook.normalize()
            player.pos = self.hook_point - direction * self.rope_length
            
            # Project velocity to be tangent to rope (perpendicular to rope direction)
            # This prevents the rope from stretching
            vel_along_rope = player.vel.dot(direction)
            if vel_along_rope < 0:  # Only remove velocity pulling away from hook
                player.vel -= direction * vel_along_rope
    
    def adjust_rope_length(self, direction, speed=3):
        """Adjust rope length (W to shorten, S to lengthen)
        
        Args:
            direction: int - negative to shorten, positive to lengthen
            speed: int - pixels per frame adjustment speed
        """
        if self.active:
            min_length = 50
            max_length = 800
            self.rope_length += direction * speed
            self.rope_length = max(min_length, min(max_length, self.rope_length))
    
    def release(self):
        """Clean release back to normal movement"""
        self.active = False
        self.throwing = False
        self.hook_point = None
        self.hook_projectile = None
        self.rope_length = 0
    
    def draw(self, screen, player_pos):
        """Draw hook and rope
        
        Args:
            screen: pygame display surface
            player_pos: pygame.Vector2 - player position for rope endpoint
        """
        # Draw rope line if attached
        if self.active and self.hook_point:
            pygame.draw.line(screen, (80, 80, 80), player_pos, self.hook_point, 3)
            # Draw hook anchor point
            pygame.draw.circle(screen, (60, 60, 60), self.hook_point, 6)
        
        # Draw hook projectile during throwing
        if self.throwing and self.hook_projectile:
            pygame.draw.circle(screen, (100, 100, 100), self.hook_projectile, 5)
