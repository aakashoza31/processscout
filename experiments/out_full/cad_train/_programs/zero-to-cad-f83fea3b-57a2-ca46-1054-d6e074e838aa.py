import sand3d as s3d

BASE_WIDTH = 80.0
BASE_LENGTH = 80.0
BASE_HEIGHT = 15.0
STEP_WIDTH = 60.0
STEP_LENGTH = 60.0
STEP_HEIGHT = 10.0
HEX_RADIUS = 12.0
HEX_DEPTH = 5.0
RHOMBUS_WIDTH = 8.0
RHOMBUS_HEIGHT = 14.0
RHOMBUS_DEPTH = 4.0
RHOMBUS_OFFSET = 8.0
RHOMBUS_COUNT = 6
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0

base = s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_LENGTH), BASE_HEIGHT)
step = s3d.at(s3d.extrude("Step", s3d.rect(STEP_WIDTH, STEP_LENGTH), STEP_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, step)
s3d.fillet(base, FILLET_RADIUS, edges="side")
top = base.face("top")
s3d.pocket(base, s3d.polygon(6, HEX_RADIUS), depth=HEX_DEPTH, on=top)
pockets = s3d.extrude("Rhombus pockets", s3d.rect(RHOMBUS_WIDTH, RHOMBUS_HEIGHT), RHOMBUS_DEPTH)
pockets = s3d.at(pockets, z=BASE_HEIGHT + STEP_HEIGHT - RHOMBUS_DEPTH)
pockets = s3d.at(pockets, rz=45, on=s3d.ring(RHOMBUS_COUNT, HEX_RADIUS + RHOMBUS_OFFSET))
s3d.cut(base, pockets)