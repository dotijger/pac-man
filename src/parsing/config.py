from pydantic import BaseModel, Field, ConfigDict
from typing import Literal


class GameConfig(BaseModel):
    model_config = ConfigDict(extra='ignore')

    highscore_filename: str = Field(default="highscore", frozen=True)
    level: int = Field(default=10, ge=1, frozen=True)
    width: int = Field(default=20, ge=1, frozen=True)
    height: int = Field(default=20, ge=1, frozen=True)
    lives: int = Field(default=3, ge=1, frozen=True)
    pacgum: int = Field(default=42, ge=0, frozen=True)
    points_per_pacgum: int = Field(default=10, ge=0, frozen=True)
    points_per_super_pacgum: int = Field(default=50, ge=0, frozen=True)
    points_per_ghost: int = Field(default=200, ge=0, frozen=True)
    seed: int = Field(default=42, frozen=True)
    level_max_time: int = Field(default=90, ge=1, le=10000, frozen=True)
    resolution: int = Field(default=4, ge=0, le=4, frozen=True)
    language: Literal["en", "nl", "fr", "es", "de"] = "nl"


class LevelConfig(BaseModel):
    width: int = Field(default=20, ge=1, frozen=True)
    height: int = Field(default=20, ge=1, frozen=True)
    seed: int = Field(default=42, frozen=True)
    pacgum: int = Field(default=42, ge=0, frozen=True)
    level_max_time: int = Field(default=90, ge=1, le=10000, frozen=True)
