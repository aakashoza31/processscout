import sand3d as s3d
import math

PLATE_LENGTH = 100
PLATE_WIDTH = 80
PLATE_THICKNESS = 5
BOSS_LENGTH = 40
BOSS_WIDTH = 30
BOSS_HEIGHT = 10
HOLE_CLEARANCE_DIA = 8.5
HOLE_OFFSET = 10
COUNTERSINK_ANGLE = 82
CHAMFER_SIZE = 1
FILLET_RADIUS = 1.5
RIB_WIDTH = 5
RIB_LENGTH = 30
RIB_HEIGHT = 2.5

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="all", angle=30)
boss = s3d.at(s3d.box("boss", BOSS_LENGTH, BOSS_WIDTH, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.fillet(boss, FILLET_RADIUS, edges="all")
s3d.join(plate, boss)
rib = s3d.box("rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT)
y_ribs = s3d.at(rib, on=s3d.grid(2, 1, 0, PLATE_WIDTH - RIB_WIDTH))
x_ribs = s3d.at(s3d.box("side rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(2, 1, PLATE_LENGTH - RIB_WIDTH, 0))
s3d.join(plate, y_ribs, x_ribs)
s3d.hole(plate, HOLE_CLEARANCE_DIA, on=s3d.grid(2, 2, BOSS_LENGTH - 2 * HOLE_OFFSET, BOSS_WIDTH - 2 * HOLE_OFFSET), csk=(HOLE_CLEARANCE_DIA + 2 * (HOLE_CLEARANCE_DIA / 2 / math.tan(math.radians(COUNTERSINK_ANGLE / 2))) * math.tan(math.radians(COUNTERSINK_ANGLE / 2)), COUNTERSINK_ANGLE))