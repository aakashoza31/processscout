import sand3d as s3d
import math

HEX_FLAT_TO_FLAT = 80.0
HEX_THICKNESS = 8.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 12.0
HOLE_CLEARANCE_DIAMETER = 5.5
HOLE_PATTERN_RADIUS = 30.0
NUM_HOLES = 6
CHAMFER_SIZE = 0.5
RIB_THICKNESS = 2.0
RIB_DEPTH = 4.0
RIB_LENGTH = 25.0
RIB_OFFSET = 5.0

plate = s3d.extrude("Plate", s3d.polygon(6, HEX_FLAT_TO_FLAT / math.sqrt(3.0)), HEX_THICKNESS)
boss = s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT - CHAMFER_SIZE)
top = s3d.cone("Boss chamfer", BOSS_RADIUS * 2, CHAMFER_SIZE, d2=(BOSS_RADIUS - CHAMFER_SIZE) * 2)
top = s3d.at(top, z=BOSS_HEIGHT - CHAMFER_SIZE)
boss = s3d.join(boss, top)
boss = s3d.at(boss, z=HEX_THICKNESS)
s3d.join(plate, boss)