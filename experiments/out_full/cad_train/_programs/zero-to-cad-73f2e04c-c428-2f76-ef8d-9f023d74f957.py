import sand3d as s3d
import math

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 8.0
POCKET_LEN = 20.0
POCKET_WID = 20.0
POCKET_DEPTH = 6.0
COUNTERSINK_DIA = 12.0
BOLT_HOLE_DIA = 8.0
COUNTERSINK_ANGLE = 45.0
CHAMFER_DIST = 1.0
SLOT_THICK = 4.0
SLOT_DEPTH = 4.0
SLOT_SPACING = 12.0

arm = s3d.box("Arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
s3d.pocket(arm, s3d.rect(POCKET_LEN, POCKET_WID), depth=POCKET_DEPTH, on=s3d.Frame((ARM_LENGTH / 2 - POCKET_LEN / 2, 0, ARM_THICKNESS)))
s3d.hole(arm, BOLT_HOLE_DIA, on=(ARM_LENGTH / 2, 0))
s3d.hole(arm, BOLT_HOLE_DIA, csk=(COUNTERSINK_DIA, COUNTERSINK_ANGLE), on=(ARM_LENGTH / 2, 0))
slot_frames = s3d.grid(6, 1, SLOT_SPACING, on=s3d.Frame((0, 0, 0), normal=(0, 0, -1))).move(x=-SLOT_SPACING / 3)
s3d.pocket(arm, s3d.rect(SLOT_THICK, ARM_WIDTH + 2), depth=SLOT_DEPTH, on=slot_frames)
s3d.chamfer(arm, CHAMFER_DIST, edges="top")