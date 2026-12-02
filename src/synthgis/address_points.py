"""
SiteStructureAddressPoint generation.

Creates NENA/CLDXF-compliant address points by combining:
- Street address ranges (from streets)
- Building footprints (from parcels)
- Sub-addresses (from buildings)
- Placement logic (entrance, centroid, etc.)
"""

from __future__ import annotations

import geopandas as gpd
import numpy as np
from shapely.geometry import Point, LineString
from shapely import line_interpolate_point, make_valid, set_precision

from .config import TownSpec
from .streets.addressing import (
    interpolate_address_point,
    generate_address_points_for_segment,
    StreetAddressRanges,
    AddressRange,
    Parity,
)
from .buildings.subaddress import SubAddress, SubAddressGenerator
from .seeding import SeetState, make_nguid
