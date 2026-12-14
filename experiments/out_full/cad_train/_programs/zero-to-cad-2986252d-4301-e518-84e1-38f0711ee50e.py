import sand3d as s3d
import math

PLATE_OUTER_RADIUS = 45.0
PLATE_THICKNESS = 8.0
CHAMFER_DISTANCE = 2.0
HEX_BOSS_FLAT_TO_FLAT = 20.0
HEX_BOSS_HEIGHT = 6.0
HOLE_DIAMETER = 8.0
HOLE_RADIUS_FROM_CENTER = 30.0
RIB_LENGTH = 30.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0

HEX_RADIUS = HEX_BOSS_FLAT_TO_FLAT / math.sqrt(3)
RIB_RADIUS = RIB_LENGTH / 2 + HEX_BOSS_FLAT_TO_FLAT / 2 + 2
HOLE_CUT_DEPTH = PLATE_THICKNESS + HEX_BOSS_HEIGHT + 2 * CHAMFER_DISTANCE

plate = s3d.cylinder("plate", 2 * PLATE_OUTER_RADIUS, PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top bottom", angle=30)

boss = s3d.extrude("hex boss", s3d.polygon(6, 2 * HEX_RADIUS), HEX_BOSS_HEIGHT)
boss = s3d.at(boss, rz=30, z=PLATE_THICKNESS)
s3d.join(plate, boss)

rib = s3d.box("rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT)
ribs = s3d.at(rib, z=(PLATE_THICKNESS - RIB_HEIGHT) / 2, on=s3d.ring(4, RIB_RADIUS))
s3d.join(plate, ribs)

s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(4, HOLE_RADIUS_FROM_CENTER), depth=HOLE_CUT_DEPTH)
