"""
Flora Dash - Python & Pygame Edition con Telemetría Deportiva y Análisis de Patrones
Un juego arcade de esquivar obstáculos y recolectar flores con aceleración progresiva.
"""

import sys
import os
import math
import time
import json
import csv
import random
from datetime import datetime
import numpy as np
import pygame

# Initialize Pygame & Audio Mixer
pygame.init()
try:
    pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
except Exception:
    pass

# Display Constants
WIDTH, HEIGHT = 840, 600
FPS = 60
TITLE = "🌸 Flora Dash ⚡ (Pygame Edition con Telemetría)"

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(TITLE)
clock = pygame.time.Clock()

# File paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HIGHSCORE_FILE = os.path.join(BASE_DIR, "highscore.txt")
MATCH_HISTORY_JSON = os.path.join(BASE_DIR, "match_history.json")
MATCH_HISTORY_CSV = os.path.join(BASE_DIR, "match_history.csv")
TELEMETRY_LOG = os.path.join(BASE_DIR, "telemetry_events.jsonl")

# Sound Synthesis Helper
class SynthSounds:
    def __init__(self):
        self.enabled = pygame.mixer.get_init() is not None

    def _create_sound(self, wave_data):
        if not self.enabled:
            return None
        try:
            stereo = np.column_stack((wave_data, wave_data))
            return pygame.sndarray.make_sound(stereo)
        except Exception:
            return None

    def tone(self, freq, duration=0.1, volume=0.2, form="sine"):
        if not self.enabled:
            return None
        sr = 44100
        n_samples = int(sr * duration)
        t = np.linspace(0, duration, n_samples, False)
        
        if form == "sine":
            w = np.sin(2 * np.pi * freq * t)
        elif form == "triangle":
            w = 2 * np.abs(2 * (t * freq - np.floor(t * freq + 0.5))) - 1
        elif form == "sawtooth":
            w = 2 * (t * freq - np.floor(t * freq + 0.5))
        elif form == "square":
            w = np.sign(np.sin(2 * np.pi * freq * t))
        else:
            w = np.sin(2 * np.pi * freq * t)

        env = np.exp(-t * (4.5 / duration))
        samples = (w * env * volume * 32767).astype(np.int16)
        return self._create_sound(samples)

    def chord(self, freqs, duration=0.2, volume=0.15):
        if not self.enabled:
            return None
        sr = 44100
        n_samples = int(sr * duration)
        t = np.linspace(0, duration, n_samples, False)
        combined = np.zeros(n_samples)
        for f in freqs:
            combined += np.sin(2 * np.pi * f * t)
        combined /= len(freqs)
        env = np.exp(-t * (4.0 / duration))
        samples = (combined * env * volume * 32767).astype(np.int16)
        return self._create_sound(samples)

synth = SynthSounds()
snd_flower = synth.tone(520, 0.08, 0.18, "triangle")
snd_golden = synth.chord([523, 659, 783, 1046], 0.28, 0.22)
snd_dash = synth.tone(320, 0.12, 0.12, "square")
snd_hit = synth.tone(130, 0.22, 0.28, "sawtooth")
snd_speedup = synth.chord([440, 660, 880], 0.2, 0.18)
snd_gameover = synth.chord([330, 261, 196], 0.45, 0.3)

def play_sfx(snd):
    if snd:
        try:
            snd.play()
        except Exception:
            pass

# High Score Storage
def load_highscore():
    try:
        if os.path.exists(HIGHSCORE_FILE):
            with open(HIGHSCORE_FILE, "r") as f:
                return int(f.read().strip())
    except Exception:
        pass
    return 0

def save_highscore(score):
    try:
        with open(HIGHSCORE_FILE, "w") as f:
            f.write(str(score))
    except Exception:
        pass

# Fonts
font_title = pygame.font.SysFont("segoe ui, arial, sans-serif", 44, bold=True)
font_big = pygame.font.SysFont("segoe ui, arial, sans-serif", 30, bold=True)
font_med = pygame.font.SysFont("segoe ui, arial, sans-serif", 20, bold=True)
font_small = pygame.font.SysFont("segoe ui, arial, sans-serif", 15, bold=True)

# Particle Class
class Particle:
    def __init__(self, x, y, color, speed_mult=1.0):
        self.x = x
        self.y = y
        self.color = color
        angle = random.uniform(0, math.tau)
        spd = random.uniform(30, 110) * speed_mult
        self.vx = math.cos(angle) * spd
        self.vy = math.sin(angle) * spd
        self.radius = random.uniform(2, 4.5)
        self.life = 1.0
        self.decay = random.uniform(1.8, 3.0)

    def update(self, dt):
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.life -= self.decay * dt

    def draw(self, surface):
        if self.life > 0:
            rad = max(1, int(self.radius * self.life))
            pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), rad)

# Floating Text Class
class FloatText:
    def __init__(self, text, x, y, color):
        self.text = text
        self.x = x
        self.y = y
        self.color = color
        self.life = 1.0
        self.vy = -45

    def update(self, dt):
        self.y += self.vy * dt
        self.life -= dt * 1.5

    def draw(self, surface):
        if self.life > 0:
            rendered = font_small.render(self.text, True, self.color)
            alpha_surf = rendered.copy()
            alpha_surf.set_alpha(int(self.life * 255))
            rect = alpha_surf.get_rect(center=(int(self.x), int(self.y)))
            surface.blit(alpha_surf, rect)

# Telemetry Tracker
class MatchTelemetry:
    def __init__(self):
        self.reset()

    def reset(self):
        self.match_id = int(time.time())
        self.start_timestamp = datetime.now().isoformat()
        self.start_time = time.time()
        
        # Action counters
        self.key_presses = 0
        self.mouse_clicks = 0
        self.dashes_total = 0
        self.dashes_hit_enemy = 0
        self.flowers_normal = 0
        self.flowers_golden = 0
        
        # Spatial Tracking
        self.time_center = 0.0
        self.time_borders = 0.0
        self.time_corners = 0.0
        self.positions_sampled = []
        self.sample_timer = 0.0
        
        # Damage & Death logs
        self.damage_events = []
        self.death_cause = "Superviviente"
        self.death_coords = None
        self.dist_to_flower_on_damage = []

    def sample_position(self, px, py, dt):
        self.sample_timer += dt
        # Identify Zone
        is_corner = (px < 130 or px > WIDTH - 130) and (py < 110 or py > HEIGHT - 110)
        is_border = (px < 90 or px > WIDTH - 90 or py < 80 or py > HEIGHT - 80)
        
        if is_corner:
            self.time_corners += dt
        elif is_border:
            self.time_borders += dt
        else:
            self.time_center += dt

        if self.sample_timer >= 0.15: # Sample position every 150ms
            self.sample_timer = 0.0
            self.positions_sampled.append((round(px, 1), round(py, 1)))

    def record_damage(self, px, py, obs_type, nearest_flower_dist):
        self.damage_events.append({
            "time_offset": round(time.time() - self.start_time, 2),
            "obstacle": obs_type,
            "x": round(px, 1),
            "y": round(py, 1),
            "dist_to_nearest_flower": round(nearest_flower_dist, 1) if nearest_flower_dist else None
        })
        if nearest_flower_dist is not None:
            self.dist_to_flower_on_damage.append(nearest_flower_dist)

    def log_event(self, event_type, details):
        payload = {
            "match_id": self.match_id,
            "timestamp": datetime.now().isoformat(),
            "elapsed": round(time.time() - self.start_time, 2),
            "event": event_type,
            **details
        }
        try:
            with open(TELEMETRY_LOG, "a", encoding="utf-8") as f:
                f.write(json.dumps(payload, ensure_ascii=False) + "\n")
        except Exception:
            pass

    def finalize(self, score, flowers, max_speed):
        duration = round(time.time() - self.start_time, 2)
        total_time = max(duration, 0.01)
        
        # Greed Analysis: Did you take damage within 75px of a flower?
        greed_hits = sum(1 for d in self.dist_to_flower_on_damage if d < 75)
        greed_pct = round((greed_hits / len(self.dist_to_flower_on_damage) * 100), 1) if self.dist_to_flower_on_damage else 0.0

        corner_pct = round((self.time_corners / total_time) * 100, 1)
        border_pct = round((self.time_borders / total_time) * 100, 1)
        center_pct = round((self.time_center / total_time) * 100, 1)

        summary = {
            "match_id": self.match_id,
            "timestamp": self.start_timestamp,
            "duration_seconds": duration,
            "score": score,
            "flowers_collected": flowers,
            "max_speed_reached": round(max_speed, 2),
            "dashes_used": self.dashes_total,
            "dashes_successful": self.dashes_hit_enemy,
            "dash_efficiency_pct": round((self.dashes_hit_enemy / max(1, self.dashes_total)) * 100, 1),
            "cause_of_death": self.death_cause,
            "death_x": self.death_coords[0] if self.death_coords else None,
            "death_y": self.death_coords[1] if self.death_coords else None,
            "greed_index_pct": greed_pct,
            "corner_stay_pct": corner_pct,
            "center_stay_pct": center_pct,
            "border_stay_pct": border_pct,
            "actions_per_min": round(((self.key_presses + self.mouse_clicks) / total_time) * 60, 1),
            "damage_history": self.damage_events
        }

        # 1. Append to JSON match history
        history = []
        if os.path.exists(MATCH_HISTORY_JSON):
            try:
                with open(MATCH_HISTORY_JSON, "r", encoding="utf-8") as f:
                    history = json.load(f)
            except Exception:
                history = []
        
        history.append(summary)
        try:
            with open(MATCH_HISTORY_JSON, "w", encoding="utf-8") as f:
                json.dump(history, f, indent=2, ensure_ascii=False)
        except Exception:
            pass

        # 2. Append to CSV
        file_exists = os.path.exists(MATCH_HISTORY_CSV)
        csv_keys = [
            "match_id", "timestamp", "duration_seconds", "score", "flowers_collected",
            "max_speed_reached", "dashes_used", "dash_efficiency_pct", "cause_of_death",
            "greed_index_pct", "corner_stay_pct", "center_stay_pct", "actions_per_min"
        ]
        try:
            with open(MATCH_HISTORY_CSV, "a", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=csv_keys, extrasaction="ignore")
                if not file_exists:
                    writer.writeheader()
                writer.writerow(summary)
        except Exception:
            pass

        return summary


# Main Game Class
class Game:
    def __init__(self):
        self.state = "START"  # "START" | "PLAYING" | "GAMEOVER"
        self.score = 0
        self.flowers_count = 0
        self.lives = 3
        self.speed_factor = 1.0
        self.high_score = load_highscore()
        
        # Player attributes
        self.px = WIDTH / 2
        self.py = HEIGHT / 2
        self.p_radius = 18
        self.p_base_speed = 280
        self.invuln_timer = 0.0
        self.facing = 1
        self.squish_time = 0.0

        # Dash Mechanic
        self.DASH_COOLDOWN = 1.8
        self.dash_timer = self.DASH_COOLDOWN
        self.is_dashing = False
        self.dash_duration = 0.24
        self.dash_active_time = 0.0

        # Entities
        self.flowers = []
        self.obstacles = []
        self.particles = []
        self.float_texts = []
        self.player_trail = []

        # Ambient drift petals
        self.ambient_petals = []
        for _ in range(25):
            self.ambient_petals.append({
                "x": random.uniform(0, WIDTH),
                "y": random.uniform(0, HEIGHT),
                "vx": random.uniform(20, 45),
                "vy": random.uniform(15, 30),
                "color": random.choice([(255, 205, 210), (248, 187, 208), (225, 190, 231)])
            })

        self.flower_spawn_timer = 0.5
        self.obstacle_spawn_timer = 1.0
        self.screen_shake = 0.0
        
        # Telemetry
        self.telemetry = MatchTelemetry()
        self.last_summary = None

    def start_game(self):
        self.state = "PLAYING"
        self.score = 0
        self.flowers_count = 0
        self.lives = 3
        self.speed_factor = 1.0
        self.px = WIDTH / 2
        self.py = HEIGHT / 2
        self.invuln_timer = 1.5
        self.dash_timer = self.DASH_COOLDOWN
        self.is_dashing = False
        self.flowers.clear()
        self.obstacles.clear()
        self.particles.clear()
        self.float_texts.clear()
        self.player_trail.clear()
        self.screen_shake = 0.0

        self.telemetry.reset()
        self.telemetry.log_event("match_start", {"high_score_target": self.high_score})

        for _ in range(4):
            self.spawn_flower()

    def trigger_dash(self):
        if self.dash_timer >= self.DASH_COOLDOWN and self.state == "PLAYING":
            self.dash_timer = 0.0
            self.is_dashing = True
            self.dash_active_time = self.dash_duration
            self.invuln_timer = max(self.invuln_timer, self.dash_duration)
            self.telemetry.dashes_total += 1
            self.telemetry.log_event("dash_activated", {"x": self.px, "y": self.py, "speed_factor": self.speed_factor})
            play_sfx(snd_dash)
            for _ in range(16):
                self.particles.append(Particle(self.px, self.py, (0, 229, 255), 1.5))

    def spawn_flower(self):
        margin = 40
        x = random.uniform(margin, WIDTH - margin)
        y = random.uniform(margin, HEIGHT - margin)
        is_golden = random.random() < 0.14
        self.flowers.append({
            "x": x, "y": y,
            "radius": 14 if is_golden else 12,
            "is_golden": is_golden,
            "color": (255, 215, 0) if is_golden else random.choice([
                (244, 114, 182), (192, 132, 252), (56, 189, 248), (251, 146, 60)
            ]),
            "pulse": random.uniform(0, math.tau)
        })

    def spawn_obstacle(self):
        edge = random.randint(0, 3)
        margin = 30
        if edge == 0:
            x, y = random.uniform(0, WIDTH), -margin
        elif edge == 1:
            x, y = WIDTH + margin, random.uniform(0, HEIGHT)
        elif edge == 2:
            x, y = random.uniform(0, WIDTH), HEIGHT + margin
        else:
            x, y = -margin, random.uniform(0, HEIGHT)

        roll = random.random()
        obs_type = "Roca Rodante"
        if self.flowers_count >= 14 and roll < 0.35:
            obs_type = "Avispón Veloz"
        elif self.flowers_count >= 7 and roll < 0.65:
            obs_type = "Zarza Espinosa"

        tx = self.px + random.uniform(-120, 120)
        ty = self.py + random.uniform(-120, 120)
        angle = math.atan2(ty - y, tx - x)

        if obs_type == "Avispón Veloz":
            spd = 220
            radius = 13
        elif obs_type == "Zarza Espinosa":
            spd = 155
            radius = 22
        else:
            spd = random.uniform(130, 180)
            radius = random.uniform(14, 20)

        total_spd = spd * self.speed_factor

        self.obstacles.append({
            "x": x, "y": y,
            "vx": math.cos(angle) * total_spd,
            "vy": math.sin(angle) * total_spd,
            "radius": radius,
            "type": obs_type,
            "rot": 0.0,
            "rot_spd": random.uniform(-4, 4)
        })

    def take_damage(self, obstacle_name="Roca"):
        if self.invuln_timer > 0:
            return

        # Calculate nearest flower distance to assess greed
        nearest_flower_dist = None
        if self.flowers:
            nearest_flower_dist = min(math.hypot(self.px - f["x"], self.py - f["y"]) for f in self.flowers)

        self.telemetry.record_damage(self.px, self.py, obstacle_name, nearest_flower_dist)

        self.lives -= 1
        play_sfx(snd_hit)
        self.screen_shake = 16.0
        self.float_texts.append(FloatText("-1 VIDA 💔", self.px, self.py - 20, (239, 68, 68)))
        for _ in range(20):
            self.particles.append(Particle(self.px, self.py, (239, 68, 68), 1.8))

        if self.lives <= 0:
            self.state = "GAMEOVER"
            self.telemetry.death_cause = obstacle_name
            self.telemetry.death_coords = (round(self.px, 1), round(self.py, 1))
            self.last_summary = self.telemetry.finalize(self.score, self.flowers_count, self.speed_factor)
            
            play_sfx(snd_gameover)
            if self.score > self.high_score:
                self.high_score = self.score
                save_highscore(self.high_score)
        else:
            self.invuln_timer = 1.6

    def update(self, dt):
        self.squish_time += dt

        if self.dash_timer < self.DASH_COOLDOWN:
            self.dash_timer += dt

        if self.is_dashing:
            self.dash_active_time -= dt
            if self.dash_active_time <= 0:
                self.is_dashing = False

        if self.invuln_timer > 0:
            self.invuln_timer -= dt

        if self.screen_shake > 0:
            self.screen_shake = max(0.0, self.screen_shake - dt * 40)

        for ap in self.ambient_petals:
            ap["x"] += ap["vx"] * dt
            ap["y"] += ap["vy"] * dt
            if ap["x"] > WIDTH + 10:
                ap["x"] = -10
            if ap["y"] > HEIGHT + 10:
                ap["y"] = -10

        if self.state != "PLAYING":
            return

        # Player Controls & Telemetry
        keys = pygame.key.get_pressed()
        mx, my = 0, 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            mx -= 1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            mx += 1
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            my -= 1
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            my += 1

        dist = math.hypot(mx, my)
        if dist > 0:
            mx /= dist
            my /= dist
            if mx > 0:
                self.facing = 1
            elif mx < 0:
                self.facing = -1

        current_speed = self.p_base_speed * (1 + (self.speed_factor - 1) * 0.45)
        if self.is_dashing:
            current_speed *= 2.3

        self.px += mx * current_speed * dt
        self.py += my * current_speed * dt

        self.px = max(self.p_radius, min(WIDTH - self.p_radius, self.px))
        self.py = max(self.p_radius, min(HEIGHT - self.p_radius, self.py))

        # Sample position for zone and heatmap telemetry
        self.telemetry.sample_position(self.px, self.py, dt)

        # Trail
        if dist > 0 or self.is_dashing:
            if random.random() < (0.7 if self.is_dashing else 0.25):
                self.player_trail.append({"x": self.px, "y": self.py, "alpha": 0.6, "dash": self.is_dashing})

        for t in self.player_trail[:]:
            t["alpha"] -= dt * (4.0 if t["dash"] else 2.5)
            if t["alpha"] <= 0:
                self.player_trail.remove(t)

        # Spawning Timers
        self.flower_spawn_timer -= dt
        if self.flower_spawn_timer <= 0:
            max_flowers = min(7, 3 + self.flowers_count // 5)
            if len(self.flowers) < max_flowers:
                self.spawn_flower()
            self.flower_spawn_timer = max(1.0, 2.8 - self.flowers_count * 0.06)

        self.obstacle_spawn_timer -= dt
        if self.obstacle_spawn_timer <= 0:
            self.spawn_obstacle()
            delay = max(0.34, 1.4 / (self.speed_factor ** 0.85))
            self.obstacle_spawn_timer = delay

        # Flowers collision
        for fl in self.flowers[:]:
            fl["pulse"] += dt * 4
            d = math.hypot(self.px - fl["x"], self.py - fl["y"])
            if d < self.p_radius + fl["radius"] + 3:
                if fl["is_golden"]:
                    self.score += 50
                    self.telemetry.flowers_golden += 1
                    play_sfx(snd_golden)
                    self.float_texts.append(FloatText("+50 LOTO! ✨", fl["x"], fl["y"] - 10, (253, 224, 71)))
                    for _ in range(16):
                        self.particles.append(Particle(fl["x"], fl["y"], (255, 215, 0), 1.5))
                    if self.lives < 3 and random.random() < 0.45:
                        self.lives += 1
                        self.float_texts.append(FloatText("+1 VIDA ❤️", self.px, self.py - 25, (244, 63, 94)))
                else:
                    self.score += 10
                    self.telemetry.flowers_normal += 1
                    play_sfx(snd_flower)
                    self.float_texts.append(FloatText("+10", fl["x"], fl["y"] - 10, (167, 243, 208)))
                    for _ in range(12):
                        self.particles.append(Particle(fl["x"], fl["y"], fl["color"], 1.0))

                self.flowers_count += 1
                self.speed_factor = 1.0 + (self.flowers_count * 0.045)

                if self.flowers_count % 5 == 0:
                    play_sfx(snd_speedup)
                    self.float_texts.append(FloatText(f"¡x{self.speed_factor:.1f} VELOCIDAD! ⚡", self.px, self.py - 25, (251, 146, 60)))

                self.flowers.remove(fl)

        # Obstacles collision & update
        buffer = 60
        for obs in self.obstacles[:]:
            obs["x"] += obs["vx"] * dt
            obs["y"] += obs["vy"] * dt
            obs["rot"] += obs["rot_spd"] * dt

            if obs["x"] < -buffer or obs["x"] > WIDTH + buffer or obs["y"] < -buffer or obs["y"] > HEIGHT + buffer:
                self.obstacles.remove(obs)
                continue

            d = math.hypot(self.px - obs["x"], self.py - obs["y"])
            if d < self.p_radius + obs["radius"]:
                if self.is_dashing:
                    self.score += 25
                    self.telemetry.dashes_hit_enemy += 1
                    play_sfx(snd_hit)
                    for _ in range(16):
                        self.particles.append(Particle(obs["x"], obs["y"], (0, 229, 255), 1.4))
                    self.float_texts.append(FloatText("+25 💥", obs["x"], obs["y"], (56, 189, 248)))
                    self.obstacles.remove(obs)
                else:
                    self.take_damage(obs["type"])
                    self.obstacles.remove(obs)

        for p in self.particles[:]:
            p.update(dt)
            if p.life <= 0:
                self.particles.remove(p)

        for ft in self.float_texts[:]:
            ft.update(dt)
            if ft.life <= 0:
                self.float_texts.remove(ft)

    def draw(self, surface):
        ox, oy = 0, 0
        if self.screen_shake > 0:
            ox = random.uniform(-self.screen_shake, self.screen_shake)
            oy = random.uniform(-self.screen_shake, self.screen_shake)

        surface.fill((65, 120, 42))

        sz = 50
        for x in range(0, WIDTH, sz):
            for y in range(0, HEIGHT, sz):
                if ((x // sz) + (y // sz)) % 2 == 0:
                    pygame.draw.rect(surface, (70, 130, 46), (x + ox, y + oy, sz, sz))

        for ap in self.ambient_petals:
            pygame.draw.circle(surface, ap["color"], (int(ap["x"] + ox), int(ap["y"] + oy)), 3)

        for fl in self.flowers:
            fx, fy = int(fl["x"] + ox), int(fl["y"] + oy)
            petals_num = 8 if fl["is_golden"] else 6
            p_dist = fl["radius"] * 0.75
            p_rad = int(fl["radius"] * 0.55)
            for p in range(petals_num):
                a = (p / petals_num) * math.tau + fl["pulse"] * 0.2
                px = fx + math.cos(a) * p_dist
                py = fy + math.sin(a) * p_dist
                pygame.draw.circle(surface, fl["color"], (int(px), int(py)), p_rad)
            center_color = (255, 255, 255) if fl["is_golden"] else (254, 240, 138)
            pygame.draw.circle(surface, center_color, (fx, fy), int(fl["radius"] * 0.45))
            if fl["is_golden"]:
                pygame.draw.circle(surface, (255, 235, 59), (fx, fy), int(fl["radius"] + 2), 2)

        for tr in self.player_trail:
            alpha = int(tr["alpha"] * 255)
            trail_surf = pygame.Surface((self.p_radius * 2, self.p_radius * 2), pygame.SRCALPHA)
            color = (0, 229, 255, alpha) if tr["dash"] else (255, 255, 255, alpha)
            pygame.draw.circle(trail_surf, color, (self.p_radius, self.p_radius), int(self.p_radius * 0.75))
            surface.blit(trail_surf, (tr["x"] - self.p_radius + ox, tr["y"] - self.p_radius + oy))

        for obs in self.obstacles:
            ox_pos, oy_pos = int(obs["x"] + ox), int(obs["y"] + oy)
            r = int(obs["radius"])

            if obs["type"] == "Zarza Espinosa":
                pts = []
                spikes = 8
                for s in range(spikes * 2):
                    rad = r * 1.25 if s % 2 == 0 else r * 0.75
                    a = (s / (spikes * 2)) * math.tau + obs["rot"]
                    pts.append((ox_pos + math.cos(a) * rad, oy_pos + math.sin(a) * rad))
                pygame.draw.polygon(surface, (88, 28, 135), pts)
                pygame.draw.polygon(surface, (220, 38, 38), pts, 2)
            elif obs["type"] == "Avispón Veloz":
                pygame.draw.circle(surface, (245, 158, 11), (ox_pos, oy_pos), r)
                pygame.draw.line(surface, (24, 24, 27), (ox_pos - r//2, oy_pos - r//2), (ox_pos - r//2, oy_pos + r//2), 3)
                pygame.draw.line(surface, (24, 24, 27), (ox_pos + r//3, oy_pos - r//2), (ox_pos + r//3, oy_pos + r//2), 3)
                pygame.draw.circle(surface, (255, 255, 255), (ox_pos, oy_pos - r), r // 2)
            else:
                pygame.draw.circle(surface, (100, 116, 139), (ox_pos, oy_pos), r)
                pygame.draw.circle(surface, (51, 65, 85), (ox_pos, oy_pos), r, 2)

        if self.state in ("PLAYING", "START"):
            px, py = int(self.px + ox), int(self.py + oy)
            if self.invuln_timer <= 0 or int(pygame.time.get_ticks() / 80) % 2 == 0:
                p_color = (165, 243, 252) if self.is_dashing else (255, 255, 255)
                pygame.draw.circle(surface, p_color, (px, py), self.p_radius)
                pygame.draw.ellipse(surface, p_color, (px - 9, py - self.p_radius - 12, 8, 16))
                pygame.draw.ellipse(surface, p_color, (px + 1, py - self.p_radius - 12, 8, 16))
                pygame.draw.ellipse(surface, (244, 114, 182), (px - 7, py - self.p_radius - 9, 4, 11))
                pygame.draw.ellipse(surface, (244, 114, 182), (px + 3, py - self.p_radius - 9, 4, 11))
                pygame.draw.circle(surface, (244, 114, 182), (px + 7 * self.facing, py + 3), 3)
                pygame.draw.circle(surface, (15, 23, 42), (px + 6 * self.facing, py - 3), 3)
                pygame.draw.circle(surface, (255, 255, 255), (px + 7 * self.facing, py - 4), 1)
                pygame.draw.circle(surface, (236, 72, 153), (px, py - self.p_radius + 3), 4)

                if self.is_dashing:
                    pygame.draw.circle(surface, (0, 229, 255), (px, py), self.p_radius + 5, 2)

        for p in self.particles:
            p.draw(surface)

        for ft in self.float_texts:
            ft.draw(surface)

        # Top HUD Bar
        hud_surf = pygame.Surface((WIDTH, 48), pygame.SRCALPHA)
        hud_surf.fill((15, 23, 42, 215))
        surface.blit(hud_surf, (0, 0))

        hearts_text = "❤️ " * self.lives + "🖤 " * (3 - self.lives)
        heart_render = font_small.render(f"Vidas: {hearts_text}", True, (255, 255, 255))
        surface.blit(heart_render, (16, 14))

        fl_render = font_med.render(f"🌸 {self.flowers_count}", True, (244, 114, 182))
        surface.blit(fl_render, (220, 10))

        sc_render = font_med.render(f"★ {self.score}", True, (250, 204, 21))
        surface.blit(sc_render, (340, 10))

        spd_render = font_med.render(f"⚡ x{self.speed_factor:.1f}", True, (251, 146, 60))
        surface.blit(spd_render, (470, 10))

        dash_pct = min(1.0, self.dash_timer / self.DASH_COOLDOWN)
        dash_bg = pygame.Rect(620, 16, 110, 14)
        dash_fg = pygame.Rect(620, 16, int(110 * dash_pct), 14)
        pygame.draw.rect(surface, (51, 65, 85), dash_bg, border_radius=7)
        dash_color = (34, 197, 94) if dash_pct >= 1.0 else (6, 182, 212)
        pygame.draw.rect(surface, dash_color, dash_fg, border_radius=7)
        pygame.draw.rect(surface, (148, 163, 184), dash_bg, 1, border_radius=7)

        dash_lbl = font_small.render("DASH [Espacio]", True, (255, 255, 255))
        surface.blit(dash_lbl, (738, 14))

        if self.state == "START":
            self.draw_overlay(surface, "🌸 FLORA DASH ⚡", "Telemetría Activa: Cada movimiento y decisión se audita.", "¡Presiona ESPACIO para Jugar!", (34, 197, 94))
        elif self.state == "GAMEOVER":
            sub = f"Flores: {self.flowers_count}   |   Puntos: {self.score}   |   Récord: {self.high_score}"
            telemetry_hint = "Telemetría guardada en match_history.json y match_history.csv"
            self.draw_overlay(surface, f"¡CAÍSTE ANTE: {self.telemetry.death_cause.upper()}! 💥", sub, "Presiona ESPACIO o 'R' para Reintentar", (239, 68, 68), telemetry_hint)

    def draw_overlay(self, surface, title, sub, hint, accent_color, extra_hint=""):
        ov = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        ov.fill((15, 23, 42, 225))
        surface.blit(ov, (0, 0))

        t_render = font_title.render(title, True, accent_color)
        surface.blit(t_render, t_render.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 60)))

        s_render = font_med.render(sub, True, (226, 232, 240))
        surface.blit(s_render, s_render.get_rect(center=(WIDTH // 2, HEIGHT // 2)))

        h_render = font_big.render(hint, True, (255, 255, 255))
        surface.blit(h_render, h_render.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 65)))

        if extra_hint:
            eh_render = font_small.render(extra_hint, True, (56, 189, 248))
            surface.blit(eh_render, eh_render.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 115)))

        instr = font_small.render("Controles: WASD / Flechas para Moverte  •  Espacio para Turbo Dash", True, (148, 163, 184))
        surface.blit(instr, instr.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 155)))


def main():
    game = Game()
    running = True

    while running:
        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                game.telemetry.mouse_clicks += 1
            elif event.type == pygame.KEYDOWN:
                game.telemetry.key_presses += 1
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key in (pygame.K_SPACE, pygame.K_RETURN):
                    if game.state == "PLAYING":
                        game.trigger_dash()
                    else:
                        game.start_game()
                elif event.key == pygame.K_r:
                    game.start_game()

        game.update(dt)
        game.draw(screen)
        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
