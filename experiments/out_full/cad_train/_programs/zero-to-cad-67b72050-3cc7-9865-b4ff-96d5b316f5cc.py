import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_THICKNESS = 8.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 4.0
CHAMFER_DISTANCE = 2.0
HOLE_CLEARANCE = 9.0
HOLE_SPACING = 30.0
COUNTERSINK_DIAMETER = 13.0
COUNTERSINK_ANGLE = 82.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 4.0
POCKET_DEPTH = 2.0
POCKET_LENGTH = BASE_LENGTH / 2
POCKET_WIDTH = BASE_WIDTH / 2
COUNTERSINK_DEPTH = (COUNTERSINK_DIAMETER - HOLE_CLEARANCE) / 2 / math.tan(math.radians(COUNTERSINK_ANGLE) / 2)

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
rib = s3d.extrude("rib", s3d.rect(BASE_LENGTH - 2 * RIB_WIDTH, BASE_WIDTH - 2 * RIB_WIDTH), RIB_HEIGHT)
s3d.chamfer(rib, CHAMFER_DISTANCE, edges="top")
rib = s3d.at(rib, z=BASE_THICKNESS)
s3d.join(base, rib)
s3d.hole(base, HOLE_CLEARANCE, depth=BASE_WIDTH, on=s3d.grid(2, 1, HOLE_SPACING).turn(rx=90).move(z=BASE_THICKNESS / 2))
csk = s3d.cone("countersink", COUNTERSINK_DIAMETER, COUNTERSINK_DEPTH, d2=HOLE_CLEARANCE)
csk = s3d.at(csk, x=-HOLE_SPACING / 2, y=BASE_WIDTH / 2, z=BASE_THICKNESS / 2, rx=90)
csk2 = s3d.copy(csk)
csk2 = s3d.at(csk2, x=HOLE_SPACING / 2, y=BASE_WIDTH / 2, z=BASE_THICKNESS / 2, rx=90)
s3d.cut(base, csk, csk2)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=BASE_THICKNESS + RIB_HEIGHT)
s3d.join(base, boss)
pocket = s3d.extrude("underside pocket", s3d.rect(POCKET_LENGTH, POCKET_WIDTH), POCKET_DEPTH)
s3d.cut(base, pocket)
