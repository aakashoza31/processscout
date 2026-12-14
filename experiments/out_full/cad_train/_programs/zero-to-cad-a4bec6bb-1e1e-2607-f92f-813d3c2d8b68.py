import sand3d as s3d
import math

ARM_LENGTH = 80
ARM_HEIGHT = 30
ARM_THICKNESS = 10
SLOT_WIDTH = 6
SLOT_LENGTH = 48
CHAMFER_DISTANCE = 1.5
MOUNT_HOLE_DIA = 4
MOUNT_HOLE_OFFSET = 25
RIB_WIDTH = 6
RIB_HEIGHT = 8
RIB_THICKNESS = 3
RIB_SPACING = 20
POCKET_WIDTH = 30
POCKET_HEIGHT = 12
POCKET_DEPTH = 5

base = s3d.extrude("Part", s3d.ellipse(2 * ARM_LENGTH, 2 * ARM_HEIGHT), ARM_THICKNESS)
slot = s3d.extrude("Slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), ARM_THICKNESS)
s3d.cut(base, slot)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=math.degrees(0.7))
s3d.hole(base, MOUNT_HOLE_DIA, on=[(-MOUNT_HOLE_OFFSET, 0), (MOUNT_HOLE_OFFSET, 0)])
s3d.pocket(base, s3d.rect(RIB_WIDTH, RIB_HEIGHT), depth=ARM_THICKNESS, on=s3d.grid(5, 1, RIB_SPACING))
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=ARM_THICKNESS)
