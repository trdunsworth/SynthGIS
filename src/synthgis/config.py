"""
Configuration models using Pydantic

All configs are loaded from YAML and will be validated at startup
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Any, Literal

from pydantic import BaseModel, Field, field_validator
from pydantic_yaml import parse_yaml_file_as


class RoadClass(str, Enum):
    """NENA RoadClass domain values."""
    INTERSTATE = "I"
    US_HIGHWAY = "US"
    STATE_HIGHWAY = "SH"
    COUNTY = "CO"
    LOCAL = "LO"
    PRIVATE = "PV"
    RAMP = "RA"


class Parity(str, Enum):
    """NENA address pairty domain values"""
    EVEN = "E"
    ODD = "O"
    BOTH = "B"
    ZERO = "Z"


class OneWay(str, Enum):
    """NENA OneWay domain values"""
    BOTH = "B"
    FROM_TO = "FT"
    TO_FROM = "TF"
