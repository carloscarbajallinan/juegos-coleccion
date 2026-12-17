import json
import os
from pathlib import Path
from data_quest.engine.models import PlayerProfile

SAVE_DIR = Path(__file__).resolve().parent.parent.parent / "saves"
SAVE_FILE = SAVE_DIR / "player_progress.json"

class StateManager:
    """Gestiona la persistencia del perfil y progreso del jugador."""

    @staticmethod
    def load_profile() -> PlayerProfile:
        if not SAVE_FILE.exists():
            profile = PlayerProfile()
            StateManager.save_profile(profile)
            return profile

        try:
            with open(SAVE_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            return PlayerProfile(
                name=data.get("name", "Carlos"),
                level=data.get("level", 1),
                xp=data.get("xp", 0),
                energy_cores=data.get("energy_cores", 100),
                completed_challenges=data.get("completed_challenges", []),
                unlocked_worlds=data.get("unlocked_worlds", [1]),
                inventory=data.get("inventory", ["Consola de Diagnóstico v1.0"])
            )
        except Exception:
            return PlayerProfile()

    @staticmethod
    def save_profile(profile: PlayerProfile) -> None:
        SAVE_DIR.mkdir(parents=True, exist_ok=True)
        data = {
            "name": profile.name,
            "level": profile.level,
            "xp": profile.xp,
            "energy_cores": profile.energy_cores,
            "completed_challenges": profile.completed_challenges,
            "unlocked_worlds": profile.unlocked_worlds,
            "inventory": profile.inventory
        }
        with open(SAVE_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
