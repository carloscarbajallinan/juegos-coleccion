from dataclasses import dataclass, field
from typing import Callable, Any, Optional

@dataclass
class ValidationResult:
    """Resultado de la evaluación de código del jugador."""
    success: bool
    feedback: str
    stdout_output: str = ""
    error_message: Optional[str] = None
    gotcha_triggered: Optional[str] = None
    xp_earned: int = 0

@dataclass
class Challenge:
    """Reto individual de programación dentro de un Mundo."""
    challenge_id: str
    title: str
    objective: str
    business_analogy: str
    gotcha_alert: str
    starter_code: str
    hints: list[str]
    xp_reward: int
    validation_function: Callable[[str, dict[str, Any], str], tuple[bool, str]]
    required_ast_nodes: list[type] = field(default_factory=list)
    forbidden_ast_nodes: list[type] = field(default_factory=list)
    is_boss: bool = False

@dataclass
class World:
    """Mundo de aprendizaje mapeado a una semana del curso."""
    world_id: str
    number: int
    title: str
    week_mapped: str
    lore: str
    challenges: list[Challenge]

@dataclass
class PlayerProfile:
    """Estado y progreso persistente del jugador."""
    name: str = "Carlos"
    level: int = 1
    xp: int = 0
    energy_cores: int = 100
    completed_challenges: list[str] = field(default_factory=list)
    unlocked_worlds: list[int] = field(default_factory=lambda: [1])
    inventory: list[str] = field(default_factory=lambda: ["Consola de Diagnóstico v1.0"])

    def add_xp(self, amount: int) -> bool:
        """Añade XP y devuelve True si el jugador subió de nivel."""
        self.xp += amount
        new_level = (self.xp // 250) + 1
        if new_level > self.level:
            self.level = new_level
            return True
        return False

    def is_challenge_completed(self, challenge_id: str) -> bool:
        return challenge_id in self.completed_challenges

    def mark_challenge_completed(self, challenge_id: str):
        if challenge_id not in self.completed_challenges:
            self.completed_challenges.append(challenge_id)
