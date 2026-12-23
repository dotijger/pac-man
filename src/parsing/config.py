from pydantic import (
        BaseModel,
        Field,
        ConfigDict,
        model_validator,
        WrapValidator,
        ValidatorFunctionWrapHandler,
        ValidationInfo,
        ValidationError,
        )
from pydantic_core import PydanticUseDefault
from typing import Literal, Self, Annotated, Any
import random

def resort_to_default(value: Any, handler: ValidatorFunctionWrapHandler,
                      info: ValidationInfo) -> Any:
    """Replaces an invalid value with the default."""
    try:
        return handler(value)
    except ValidationError:
        print(f"Error during BaseModel config: {info.field_name}={value},"
              " using default.")
        raise PydanticUseDefault()

safe = WrapValidator(resort_to_default)


class LevelConfig(BaseModel):
    model_config = ConfigDict(extra='ignore')

    width: Annotated[int, safe] = Field(default=20, ge=5, le=27, frozen=True)
    height: Annotated[int, safe] = Field(default=16, ge=5, le=16, frozen=True)
    seed: Annotated[int, safe] = Field(default_factory=lambda: random.randrange(2**32), frozen=True)
    pacgum: Annotated[int, safe] = Field(default=42, ge=0, frozen=True)
    level_max_time: Annotated[int, safe] = Field(default=90, ge=1, le=10000, frozen=True)


class GameConfig(BaseModel):
    model_config = ConfigDict(extra='ignore')

    highscore_filename: Annotated[str, safe] = Field(default="highscore", frozen=True)
    level_count: Annotated[int, safe] = Field(default=10, ge=1, frozen=True)
    lives: Annotated[int, safe] = Field(default=3, ge=1, le=5, frozen=True)
    levels: Annotated[list[LevelConfig], safe] = Field(default_factory=lambda: [LevelConfig(seed=42)])
    points_per_pacgum: Annotated[int, safe] = Field(default=10, ge=0, frozen=True)
    points_per_super_pacgum: Annotated[int, safe] = Field(default=50, ge=0, frozen=True)
    points_per_ghost: Annotated[int, safe] = Field(default=200, ge=0, frozen=True)
    resolution: Annotated[int, safe] = Field(default=4, ge=0, le=4, frozen=True)
    language: Annotated[Literal["en", "nl", "fr", "es", "de"], safe] = "nl"

    @model_validator(mode="after")
    def ensure_level_count(self) -> Self:
        """Extends the levels list if automatically generated and falling short
        of the amount of levels specified, deletes levels if levels provided
        exceeds the level specified. So the level specified is respected,
        regardless of the amount of level configs provided. If levelconfigs are
        missing, there are automatic levels generated based on the specified
        width height etc of the default levelconfig. Only seed is adjusted
        so the maze generated does differ."""
        missing = self.level_count - len(self.levels)
        self.levels.extend(LevelConfig() for _ in range(missing))
        del self.levels[self.level_count:]
        return self
