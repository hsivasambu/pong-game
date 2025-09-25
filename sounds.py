import pygame
from settings import SOUND_ENABLED

class SoundManager:
    def __init__(self):
        pygame.mixer.init()
        self.sound_enabled = SOUND_ENABLED

        # Create simple sound effects using basic tones
        self.paddle_hit_sound = self.create_simple_beep(800, 0.1)
        self.menu_move_sound = self.create_simple_beep(600, 0.05)
        self.menu_select_sound = self.create_simple_beep(400, 0.15)

    def create_simple_beep(self, frequency, duration):
        """Create a simple beep sound effect"""
        sample_rate = 22050
        frames = int(duration * sample_rate)

        # Create a simple sine wave
        import math
        arr = []
        for i in range(frames):
            wave_value = 4096 * math.sin(frequency * 2 * math.pi * i / sample_rate)
            # Apply fade out
            fade = 1.0 - (i / frames)
            wave_value *= fade
            # Convert to 16-bit integers and create stereo
            sample = int(wave_value)
            arr.append([sample, sample])

        # Create pygame sound
        try:
            import numpy as np
            sound_array = np.array(arr, dtype=np.int16)
            sound = pygame.sndarray.make_sound(sound_array)
            return sound
        except:
            # Fallback: return None if numpy/sndarray doesn't work
            return None

    def play_paddle_hit(self):
        if self.sound_enabled and self.paddle_hit_sound:
            self.paddle_hit_sound.play()

    def play_menu_move(self):
        if self.sound_enabled and self.menu_move_sound:
            self.menu_move_sound.play()

    def play_menu_select(self):
        if self.sound_enabled and self.menu_select_sound:
            self.menu_select_sound.play()

    def set_sound_enabled(self, enabled):
        self.sound_enabled = enabled