import sand3d as s3d
import math

OUTER_RADIUS = 45.0
RIB_THICKNESS = 5.0
BLOCK_HEIGHT = 20.0
RIB_HEIGHT = 30.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 5.0
HOLE_PATTERN_RADIUS = 37.0
HOLE_Z = 25.0
CHAMFER_SIZE = 1.5

body = s3d.cylinder("Part", OUTER_RADIUS * 2, BLOCK_HEIGHT)
rib = s3d.at(s3d.cylinder("rib", (OUTER_RADIUS + RIB_THICKNESS) * 2, RIB_HEIGHT - BLOCK_HEIGHT), z=BLOCK_HEIGHT)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=BLOCK_HEIGHT)
s3d.join(body, rib, boss)
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(4, HOLE_PATTERN_RADIUS), depth=RIB_HEIGHT + BOSS_HEIGHT)
s3d.chamfer(body, CHAMFER_SIZE, edges="all", angle=30)