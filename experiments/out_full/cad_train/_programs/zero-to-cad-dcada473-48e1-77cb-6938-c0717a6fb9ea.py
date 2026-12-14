import sand3d as s3d
import math

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 8.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 20.0
BOSS_FLAT_DISTANCE = 30.0
BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 8.0
HOLE_DEPTH = 5.0
HOLE_COUNT = 5
HOLE_OFFSET_RADIUS = 30.0
CHAMFER_DIM = 2.0
BOSS_RADIUS = BOSS_FLAT_DISTANCE / math.sqrt(3)

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
boss = s3d.extrude("boss", s3d.polygon(6, 2 * BOSS_RADIUS), BOSS_HEIGHT - CHAMFER_DIM)
cap = s3d.extrude("boss_cap", s3d.polygon(6, 2 * BOSS_RADIUS), CHAMFER_DIM, taper=math.degrees(math.atan((BOSS_RADIUS - (BOSS_RADIUS - CHAMFER_DIM / math.cos(math.pi / 6))) / CHAMFER_DIM)))
cap = s3d.at(cap, z=BOSS_HEIGHT - CHAMFER_DIM)
s3d.join(plate, boss, cap)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(HOLE_COUNT, HOLE_OFFSET_RADIUS).move(z=PLATE_THICKNESS))