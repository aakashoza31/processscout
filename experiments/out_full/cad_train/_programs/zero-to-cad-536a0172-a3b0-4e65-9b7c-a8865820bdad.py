import sand3d as s3d
import math

ARM_LENGTH = 80.0
HEX_FLAT_TO_FLAT = 20.0
THREAD_DIA = 6.0
THREAD_DEPTH = 15.0
COUNTERBORE_DIA = 10.0
COUNTERBORE_DEPTH = 4.0
CHAMFER = 1.0
SLOT_WIDTH = 6.0
SLOT_LEN = 30.0
SLOT_DEPTH = 10.0
MOUNT_HOLE_DIA = 4.0
MOUNT_SPACING = 30.0

arm = s3d.extrude("Hexagonal arm", s3d.polygon(6, HEX_FLAT_TO_FLAT / math.cos(math.pi / 6)), ARM_LENGTH)
arm = s3d.at(arm, rz=30)
s3d.chamfer(arm, CHAMFER)
s3d.hole(arm, THREAD_DIA, depth=THREAD_DEPTH, cbore=(COUNTERBORE_DIA, COUNTERBORE_DEPTH), on=arm.face("top"))
slot = s3d.at(s3d.extrude("Side slot tool", s3d.rect(SLOT_DEPTH + CHAMFER, SLOT_WIDTH), SLOT_LEN), x=HEX_FLAT_TO_FLAT / 4, z=(ARM_LENGTH - SLOT_LEN) / 2)
s3d.cut(arm, slot)