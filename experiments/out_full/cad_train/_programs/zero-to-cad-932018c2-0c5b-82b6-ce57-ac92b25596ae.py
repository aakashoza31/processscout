import sand3d as s3d
import math

PLATE_WIDTH = 50.0
PLATE_HEIGHT = 30.0
PLATE_THICKNESS = 4.0
ARM_LENGTH = 35.0
ARM_WIDTH = 12.0
ARM_ANGLE = 30.0
RIB_SPACING = 8.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0
LATCH_TAB_LENGTH = 12.0
LATCH_TAB_WIDTH = 4.0
LATCH_TAB_THICKNESS = 3.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 8.0
CHAMFER_DIST = 0.8

base = s3d.box("Bracket", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
arm = s3d.box("Arm", ARM_WIDTH, ARM_LENGTH, PLATE_THICKNESS)
arm = s3d.at(arm, x=PLATE_WIDTH / 2 + ARM_WIDTH / 2, rz=ARM_ANGLE)
other_arm = s3d.transform(s3d.copy(arm), mirror="x")
s3d.join(base, arm, other_arm)
rib_count = int((PLATE_WIDTH - RIB_SPACING) // RIB_SPACING)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING).move(x=-RIB_SPACING * (rib_count - 1) / 2 - RIB_SPACING / 2), z=PLATE_THICKNESS - RIB_HEIGHT / 2)
s3d.join(base, ribs)
tab = s3d.box("LatchTab", LATCH_TAB_LENGTH, LATCH_TAB_WIDTH, LATCH_TAB_THICKNESS)
tab = s3d.at(tab, x=PLATE_WIDTH / 2 + ARM_WIDTH / 2, z=(PLATE_THICKNESS - LATCH_TAB_THICKNESS) / 2)
s3d.join(base, tab)
s3d.hole(base, MOUNT_HOLE_DIA, depth=PLATE_THICKNESS + 2.0, on=s3d.grid(2, 1, MOUNT_HOLE_OFFSET * 2).move(y=MOUNT_HOLE_OFFSET))
s3d.chamfer(base, CHAMFER_DIST, edges="top")