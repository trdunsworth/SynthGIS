"""
SynthGIS - Synthetic GIS Generator for NENA NG9-1-1 Standards Compliance

A procedural generator that produces synthetic towns and cities that should be NENA-STA-006.3 compliant.
This data can be used for NG9-1-1 testing, training, and integration with SynthCCD's incident generators
"""

__version__ = "0.0.1"
__author__ = "Tony Dunsworth PhD"
__license__ = "BSD"

__all__: list[str] = [
    "TownSpec",
    "CRSConfig",
    "StreetHierarchyConfig",
    "ZoningConfig",
    "SeedState",
    "create_routing_app",
    "RoutingService",
    "create_last_app",
    "LoSTService",
]
