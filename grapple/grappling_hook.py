import pygame
import math

# TODO: When modifying grappling hook mechanics, update visual documentation:
# - docs/visual-guide/ROPE_MECHANICS.md
# - Record new GIFs following docs/visual-guide/recording-instructions.md
# - Update affected GIF files in docs/visual-guide/gifs/

class GrapplingHook:
    def __init__(self):
        self.is_active = False
        self.hook_pos = None
        self.rope_length = 0
        self.is_throwing = False
        self.throw_speed = 20
        self.throw_direction = pygame.Vector2(0, 0)
        self.start_pos = pygame.Vector2(0, 0)
        
    def throw_hook(self, start_pos, target_pos):
        """Simple straight line hook throwing
        
        Visual Documentation: basic-hook-throw.gif
        Update GIF if throw speed, trajectory, or visual feedback changes.
        """
        if self.is_active or self.is_throwing:
            # If already attached or throwing, release the hook
            self.release_hook()
            return
            
        # Calculate throw direction
        direction = target_pos - start_pos
        if direction.length() > 0:
            self.throw_direction = direction.normalize()
            self.start_pos = pygame.Vector2(start_pos)
            self.is_throwing = True
    
    def update_hook_throwing(self, platforms, player_pos):
        """Update hook position during throwing animation"""
        if not self.is_throwing:
            return False
            
        # Move hook in throw direction
        self.start_pos += self.throw_direction * self.throw_speed
        
        # Check for collision with platforms
        for platform in platforms:
            hook_rect = pygame.Rect(self.start_pos, (5, 5))
            if hook_rect.colliderect(platform.rect):
                # Hook attached to platform
                self.hook_pos = pygame.Vector2(self.start_pos)
                self.rope_length = (self.hook_pos - player_pos).length()
                self.is_active = True
                self.is_throwing = False
                return True
        
        # Check if hook went off screen (max distance)
        if self.start_pos.length() > 2000:
            self.is_throwing = False
            
        return False
    
    def update_player_swing(self, player):
        """Simple pendulum physics for player
        
        Visual Documentation: pendulum-swing.gif
        Update GIF if swinging physics, gravity, or constraints change.
        """
        if not self.is_active or self.hook_pos is None:
            return
        
        # Calculate distance to hook
        to_hook = self.hook_pos - player.pos
        distance = to_hook.length()
        
        # Constrain player to rope length (circle around hook point)
        if distance > self.rope_length:
            # Pull player back to rope length
            direction = to_hook.normalize()
            player.pos = self.hook_pos - direction * self.rope_length
            
            # Project velocity to be tangent to rope (perpendicular to rope direction)
            vel_along_rope = player.vel.dot(direction)
            if vel_along_rope < 0:  # Only remove velocity component pulling away from hook
                player.vel -= direction * vel_along_rope
    
    def adjust_rope_length(self, direction, adjust_speed=2):
        """Optional rope length adjustment (W/S keys)
        direction: -1 for up (shorten), 1 for down (lengthen)
        
        Visual Documentation: rope-adjustment.gif
        Update GIF if min/max length, adjustment speed, or behavior changes.
        """
        if self.is_active:
            min_length = 50
            max_length = 800
            self.rope_length += direction * adjust_speed
            self.rope_length = max(min_length, min(max_length, self.rope_length))
    
    def release_hook(self):
        """Clean release back to normal movement
        
        Visual Documentation: hook-release.gif
        Update GIF if release behavior or jump boost changes.
        """
        self.is_active = False
        self.is_throwing = False
        self.hook_pos = None
        self.rope_length = 0
        self.start_pos = pygame.Vector2(0, 0)
    
    def draw(self, screen, player_pos):
        """Draw simple line between player and hook"""
        # Draw rope line if attached
        if self.is_active and self.hook_pos:
            pygame.draw.line(screen, (100, 100, 100), player_pos, self.hook_pos, 2)
            # Draw hook at attach point
            pygame.draw.circle(screen, (100, 100, 100), self.hook_pos, 5)
        
        # Draw hook during throwing
        if self.is_throwing:
            pygame.draw.circle(screen, (150, 150, 150), self.start_pos, 4)
            pygame.draw.line(screen, (100, 100, 100), self.start_pos, self.start_pos - self.throw_direction * 10, 2)
