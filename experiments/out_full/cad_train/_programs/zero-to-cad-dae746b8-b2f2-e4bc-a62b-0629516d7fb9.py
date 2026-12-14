import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 8.0
RIB_HEIGHT = 12.0
RIB_BASE = 30.0
RIB_ANGLE = 45.0
SET_SCREW_DIA = 4.0
SET_SCREW_HEAD_DIA = 7.0
COUNTERSINK_ANGLE = 90.0
CHAMFER_DIST = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 60.0
GUIDE_SLOT_WIDTH = 10.0
GUIDE_SLOT_LENGTH = 30.0
RIB_OFFSET = 5.0
REINFORCE_THICKNESS = 3.0
REINFORCE_HEIGHT = BASE_THICKNESS + RIB_HEIGHT

slot_center_y = BASE_WIDTH / 2 - GUIDE_SLOT_WIDTH / 2
set_screw_x = RIB_OFFSET + RIB_BASE / 2
mount_y = -BASE_WIDTH / 2 + GUIDE_SLOT_WIDTH / 2
countersink_depth = (SET_SCREW_HEAD_DIA / 2 - SET_SCREW_DIA / 2) / math.tan(math.radians(COUNTERSINK_ANGLE / 2))

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.pocket(base, s3d.rect(GUIDE_SLOT_LENGTH, GUIDE_SLOT_WIDTH), depth=BASE_THICKNESS, on=base.face("top").move(y=slot_center_y))
s3d.hole(base, SET_SCREW_DIA, csk=(SET_SCREW_HEAD_DIA, COUNTERSINK_ANGLE), on=(set_screw_x, 0))
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(y=mount_y))
rib = s3d.extrude("triangular rib", s3d.polygon(3, RIB_BASE), RIB_HEIGHT, on=s3d.Frame((RIB_OFFSET, 0, BASE_THICKNESS)).turn(rz=RIB_ANGLE + 90.0))
left = s3d.at(s3d.box("left reinforcement", REINFORCE_THICKNESS, BASE_WIDTH, REINFORCE_HEIGHT), x=-BASE_LENGTH / 2 + REINFORCE_THICKNESS / 2)
right = s3d.at(s3d.box("right reinforcement", REINFORCE_THICKNESS, BASE_WIDTH, REINFORCE_HEIGHT), x=BASE_LENGTH / 2 - REINFORCE_THICKNESS / 2)
s3d.join(base, rib, left, right)
s3d.chamfer(base, CHAMFER_DIST, angle=30.0)