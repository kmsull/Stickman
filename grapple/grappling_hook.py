import pygame
import math
from grapple.ropeSegmentTest import Rope, Segment

class GrapplingHook:
    def __init__(self):
        self.rope = None
        self.is_attached = False
        self.hook_pos = pygame.Vector2(0, 0)
        self.attach_point = pygame.Vector2(0, 0)
        self.is_throwing = False
        self.throw_speed = 20
        self.throw_direction = pygame.Vector2(0, 0)
        
    def throw_hook(self, start_pos, target_pos):
        """Initiate hook throwing from start position to target"""
        if self.is_attached or self.is_throwing:
            # If already attached or throwing, release the hook
            self.release_hook()
            return
            
        # Calculate throw direction
        direction = target_pos - start_pos
        if direction.length() > 0:
            self.throw_direction = direction.normalize()
            self.hook_pos = pygame.Vector2(start_pos)
            self.is_throwing = True
    
    def update_hook_throwing(self, platforms):
        """Update hook position during throwing animation"""
        if not self.is_throwing:
            return
            
        # Move hook in throw direction
        self.hook_pos += self.throw_direction * self.throw_speed
        
        # Check for collision with platforms
        for platform in platforms:
            hook_rect = pygame.Rect(self.hook_pos, (5, 5))
            if hook_rect.colliderect(platform.rect):
                # Hook attached to platform
                self.attach_point = pygame.Vector2(self.hook_pos)
                self.is_attached = True
                self.is_throwing = False
                return True
        
        # Check if hook went off screen (max distance)
        if self.hook_pos.length() > 2000:
            self.is_throwing = False
            
        return False
    
    def create_rope(self, player_pos):
        """Create rope from attach point to player"""
        if self.is_attached and self.rope is None:
            # Use the existing Rope class but modify start position
            self.rope = Rope(player_pos)
            # Override the rope start position to be the attach point
            self.rope.startPos = pygame.Vector2(self.attach_point)
            # Recreate rope with correct attach point
            self.rope.segments = []
            self.rope.create_rope(player_pos)
            self.rope.startPos = pygame.Vector2(self.attach_point)
            # Fix first segment to attach point
            if len(self.rope.segments) > 0:
                self.rope.segments[0].ropeStart = pygame.Vector2(self.attach_point)
                self.rope.segments[0].start = pygame.Vector2(self.attach_point)
    
    def update_rope_physics(self, gravity, speed_factor, platforms, player_pos):
        """Update rope physics each frame"""
        if self.rope and self.is_attached:
            # Update all rope segments
            self.rope.update(None, gravity, speed_factor, platforms, player_pos)
            # Ensure first segment stays at attach point
            if len(self.rope.segments) > 0:
                self.rope.segments[0].start = pygame.Vector2(self.attach_point)
    
    def get_rope_constraint_on_player(self, player_pos):
        """Calculate constraint force to keep player at rope length"""
        if not self.is_attached or not self.rope:
            return pygame.Vector2(0, 0)
        
        # Calculate total rope length
        total_length = len(self.rope.segments) * self.rope.segmentLength
        
        # Distance from attach point to player
        to_player = player_pos - self.attach_point
        distance = to_player.length()
        
        # If player is beyond rope length, constrain them
        if distance > total_length:
            # Calculate constraint vector
            if distance > 0:
                direction = to_player / distance
                constraint_pos = self.attach_point + direction * total_length
                return constraint_pos - player_pos
        
        return pygame.Vector2(0, 0)
    
    def get_swing_force(self, player_pos, player_vel):
        """Calculate swinging force on player"""
        if not self.is_attached:
            return pygame.Vector2(0, 0)
        
        # Vector from attach point to player
        to_player = player_pos - self.attach_point
        distance = to_player.length()
        
        if distance == 0:
            return pygame.Vector2(0, 0)
        
        # Perpendicular component of velocity (tangent to rope)
        rope_dir = to_player.normalize()
        vel_along_rope = player_vel.dot(rope_dir)
        
        # Centripetal acceleration
        if distance > 0:
            centripetal = rope_dir * (vel_along_rope * vel_along_rope / distance)
            return centripetal
        
        return pygame.Vector2(0, 0)
    
    def climb_rope(self, direction, climb_speed=2):
        """Move player along rope (up or down)
        direction: 1 for up, -1 for down
        """
        if not self.is_attached or not self.rope:
            return pygame.Vector2(0, 0)
        
        # Vector from attach point towards player
        if len(self.rope.segments) > 0:
            last_segment = self.rope.segments[-1]
            rope_direction = (last_segment.end - self.attach_point)
            if rope_direction.length() > 0:
                rope_direction = rope_direction.normalize()
                # Climb in opposite direction of rope for up, same for down
                return rope_direction * direction * climb_speed
        
        return pygame.Vector2(0, 0)
    
    def release_hook(self):
        """Release the grappling hook"""
        self.is_attached = False
        self.is_throwing = False
        self.rope = None
        self.hook_pos = pygame.Vector2(0, 0)
        self.attach_point = pygame.Vector2(0, 0)
    
    def draw(self, screen):
        """Draw the grappling hook and rope"""
        # Draw rope if attached
        if self.rope and self.is_attached:
            for segment in self.rope.segments:
                segment.draw(screen)
            # Draw hook at attach point
            pygame.draw.circle(screen, (100, 100, 100), self.attach_point, 5)
        
        # Draw hook during throwing
        if self.is_throwing:
            pygame.draw.circle(screen, (150, 150, 150), self.hook_pos, 4)
            pygame.draw.line(screen, (100, 100, 100), self.hook_pos, self.hook_pos - self.throw_direction * 10, 2)
