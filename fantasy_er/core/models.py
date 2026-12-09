"""
core/models.py - Classi Paziente e Medico + tabella patologie.
Segui la TAPPA 2 della GUIDA_PASSO_PASSO.txt
"""
from dataclasses import dataclass, field, asdict
import time
from typing import Literal, Dict, List, Any

# Literal types to restrict allowed states and specializations
PatientStatus = Literal["waiting", "in_treatment", "saved", "dead"]
DoctorStatus = Literal["free", "busy", "exhausted"]
Specialization = Literal["Alchemist", "Runic Surgeon", "Cleric"]


@dataclass
class Patient:
    id: int
    name: str
    race: str
    pathology: str
    survival_time: float
    treatment_time: float
    required_specialization: str
    status: PatientStatus = "waiting"
    arrival_time: float = field(default_factory=time.time)

    def remaining_time(self) -> float:
        """Returns the remaining seconds before death."""
        elapsed = time.time() - self.arrival_time
        return max(0.0, self.survival_time - elapsed)

    def severity(self) -> str:
        """Returns an emoji based on the percentage of remaining time."""
        if self.survival_time <= 0:
            return "🔴"
        percentage = (self.remaining_time() / self.survival_time) * 100
        if percentage > 60:
            return "🟢"
        elif percentage > 25:
            return "🟡"
        return "🔴"

    def to_dict(self) -> Dict[str, Any]:
        """Serializes the instance into a JSON-ready dictionary."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Patient":
        """Reconstructs a Patient object from a dictionary."""
        return cls(**data)


@dataclass
class Doctor:
    id: int
    name: str
    specialization: str
    status: DoctorStatus = "free"

    def to_dict(self) -> Dict[str, Any]:
        """Serializes the instance into a JSON-ready dictionary."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Doctor":
        """Reconstructs a Doctor object from a dictionary."""
        return cls(**data)


# --- 5. Pathologies Dictionary ---
PATHOLOGIES: Dict[str, Dict[str, Any]] = {
    "Nightshade Poisoning": {
        "typical_races": ["Elf", "Halfling", "Human"],
        "survival_time": 45.0,
        "treatment_time": 10.0,
        "specialization": "Alchemist",
    },
    "Dwarven Hammer Fracture": {
        "typical_races": ["Dwarf", "Orc", "Goliath"],
        "survival_time": 90.0,
        "treatment_time": 20.0,
        "specialization": "Runic Surgeon",
    },
    "Shadow Curse": {
        "typical_races": ["Tiefling", "Human", "Elf"],
        "survival_time": 60.0,
        "treatment_time": 15.0,
        "specialization": "Cleric",
    },
    "Partial Petrification": {
        "typical_races": ["Dwarf", "Gnome", "Goliath"],
        "survival_time": 120.0,
        "treatment_time": 25.0,
        "specialization": "Alchemist",
    },
    "Runic Blade Hemorrhage": {
        "typical_races": ["Orc", "Elf", "Dragonborn"],
        "survival_time": 35.0,
        "treatment_time": 12.0,
        "specialization": "Runic Surgeon",
    },
    "Soul Consumption": {
        "typical_races": ["Tiefling", "Elf", "Gnome"],
        "survival_time": 50.0,
        "treatment_time": 18.0,
        "specialization": "Cleric",
    },
    "Dragonfire Burn": {
        "typical_races": ["Dragonborn", "Human", "Dwarf"],
        "survival_time": 55.0,
        "treatment_time": 16.0,
        "specialization": "Alchemist",
    },
}

# --- 6. Generator Lists ---
FANTASY_NAMES: List[str] = [
    "Aldric", "Lyra", "Thorin", "Vespera", "Kaelen", "Mirabel",
    "Draven", "Sylas", "Isolde", "Garrick", "Elara", "Thrain",
    "Zara", "Borin", "Faelar", "Nyx", "Orin", "Seraphina",
]

FANTASY_RACES: List[str] = [
    "Human", "Elf", "Dwarf", "Orc", "Halfling",
    "Tiefling", "Dragonborn", "Gnome", "Goliath",
]