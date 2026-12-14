import sand3d as s3d
import math

HEX_FLAT_DIAMETER = 70.0
FLANGE_THICKNESS = 8.0
BOSS_RADIUS = 15
BOSS_HEIGHT = 15
HEX_RADIUS = HEX_FLAT_DIAMETER / (2.0 * math.cos(math.radians(30.0)))
POLYGON_DIAMETER = HEX_RADIUS

flange = s3d.extrude("Flange", s3d.polygon(6, POLYGON_DIAMETER), FLANGE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=FLANGE_THICKNESS)
s3d.join(flange, boss)