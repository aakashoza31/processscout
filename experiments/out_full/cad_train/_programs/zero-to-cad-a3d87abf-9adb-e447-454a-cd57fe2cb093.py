import sand3d as s3d
import math

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 40.0
PLATE_THICKNESS = 2.0
CORNER_RADIUS = 4.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 30.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 8.0
RIB_WIDTH = 30.0
RIB_DEPTH = 15.0
RIB_THICKNESS = 1.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 12.0
COUNTERSINK_DIA = 8.0
COUNTERSINK_ANGLE = 82.0
COUNTERSINK_DEPTH = (COUNTERSINK_DIA / 2) / math.tan(math.radians(COUNTERSINK_ANGLE / 2))
CHAMFER_DIST = 1.0

plate = s3d.at(s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS), z=RIB_THICKNESS)
s3d.pocket(plate, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=PLATE_THICKNESS, on=plate.face("top"))
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET, PLATE_HEIGHT - 2 * MOUNT_HOLE_OFFSET))
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_THICKNESS), y=-PLATE_HEIGHT / 2 + RIB_DEPTH / 2)
boss_y = PLATE_HEIGHT / 2 - BOSS_DIAMETER / 2 - MOUNT_HOLE_OFFSET
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), y=boss_y, z=RIB_THICKNESS)
s3d.join(plate, rib, boss)
countersink = s3d.at(s3d.cone("countersink", COUNTERSINK_DIA, COUNTERSINK_DEPTH, d2=0), y=0, z=RIB_THICKNESS + PLATE_THICKNESS)
s3d.cut(plate, countersink)
s3d.chamfer(plate, CHAMFER_DIST, edges="all", angle=89.0)