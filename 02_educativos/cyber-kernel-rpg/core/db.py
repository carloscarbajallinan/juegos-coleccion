"""
Módulo de Persistencia SQLite para CyberKernel RPG Suite.
Permite compartir el perfil de jugador, experiencia y avance entre las 4 versiones del juego.
"""
import sqlite3
import os
import json
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "cyberkernel.db")

class Database:
    def __init__(self, db_path=None):
        self.db_path = db_path or DB_PATH
        self.init_db()

    def get_connection(self):
        return sqlite3.connect(self.db_path)

    def init_db(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            # Tabla de Perfil del Jugador
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS player (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                handle TEXT NOT NULL UNIQUE,
                rank TEXT DEFAULT 'Script-Kiddie (Junior)',
                level INTEGER DEFAULT 1,
                xp INTEGER DEFAULT 0,
                credits INTEGER DEFAULT 100,
                last_played TEXT
            )
            """)

            # Progreso por Modo de Juego (las 4 versiones)
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS mode_stats (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                mode_id TEXT NOT NULL UNIQUE,
                mode_name TEXT NOT NULL,
                victories INTEGER DEFAULT 0,
                high_score INTEGER DEFAULT 0,
                completed_levels INTEGER DEFAULT 0,
                extra_data TEXT DEFAULT '{}'
            )
            """)

            # Bitácora de Retos y Código Resuelto
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS challenge_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                challenge_id TEXT NOT NULL,
                topic TEXT NOT NULL,
                code_submitted TEXT,
                status TEXT NOT NULL,
                error_traceback TEXT,
                timestamp TEXT
            )
            """)

            # Asegurar perfil por defecto
            cursor.execute("SELECT id FROM player WHERE id = 1")
            if not cursor.fetchone():
                cursor.execute("""
                INSERT INTO player (id, handle, rank, level, xp, credits, last_played)
                VALUES (1, 'Cipher_Master', 'Aspirante de Maestría', 1, 0, 100, ?)
                """, (datetime.now().isoformat(),))

            # Asegurar los 4 modos en las estadísticas
            modes = [
                ("cards", "PyDeck: Code Deckbuilder"),
                ("battles", "PyCombat: Duelos de Código & Tracebacks"),
                ("hacker", "CyberInfiltration: Terminal & Red de Nodos"),
                ("dungeon", "AlgoDungeon: Laberinto de Bugs & Algoritmos")
            ]
            for m_id, m_name in modes:
                cursor.execute("""
                INSERT OR IGNORE INTO mode_stats (mode_id, mode_name, victories, high_score, completed_levels, extra_data)
                VALUES (?, ?, 0, 0, 0, '{}')
                """, (m_id, m_name))

            conn.commit()

    def get_player(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, handle, rank, level, xp, credits, last_played FROM player WHERE id = 1")
            row = cursor.fetchone()
            if row:
                return {
                    "id": row[0],
                    "handle": row[1],
                    "rank": row[2],
                    "level": row[3],
                    "xp": row[4],
                    "credits": row[5],
                    "last_played": row[6]
                }
            return None

    def add_xp(self, amount):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT level, xp FROM player WHERE id = 1")
            level, xp = cursor.fetchone()
            xp += amount
            # Nivel sube cada 150 * nivel XP
            required = level * 150
            if xp >= required:
                level += 1
                xp -= required
                # Actualizar rango según nivel
                ranks = [
                    (1, "Script-Kiddie"),
                    (2, "Byte-Runner"),
                    (3, "OOP-Architect"),
                    (4, "Kernel-Cracker"),
                    (5, "Master of Code (PhD)")
                ]
                new_rank = next((r[1] for r in reversed(ranks) if level >= r[0]), "Grand Cipher")
                cursor.execute("UPDATE player SET level = ?, xp = ?, rank = ?, last_played = ? WHERE id = 1",
                               (level, xp, new_rank, datetime.now().isoformat()))
            else:
                cursor.execute("UPDATE player SET xp = ?, last_played = ? WHERE id = 1",
                               (xp, datetime.now().isoformat()))
            conn.commit()

    def record_victory(self, mode_id, score=100):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
            UPDATE mode_stats 
            SET victories = victories + 1,
                high_score = MAX(high_score, ?),
                completed_levels = completed_levels + 1
            WHERE mode_id = ?
            """, (score, mode_id))
            conn.commit()
        self.add_xp(score)

    def log_challenge(self, challenge_id, topic, code, status, traceback=""):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
            INSERT INTO challenge_log (challenge_id, topic, code_submitted, status, error_traceback, timestamp)
            VALUES (?, ?, ?, ?, ?, ?)
            """, (challenge_id, topic, code, status, traceback, datetime.now().isoformat()))
            conn.commit()

    def get_all_mode_stats(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT mode_id, mode_name, victories, high_score, completed_levels FROM mode_stats")
            rows = cursor.fetchall()
            return [
                {
                    "mode_id": r[0],
                    "name": r[1],
                    "victories": r[2],
                    "high_score": r[3],
                    "levels": r[4]
                }
                for r in rows
            ]
