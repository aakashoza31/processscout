import sand3d as s3d
import math

OUTER_WIDTH = 60.0
OUTER_HEIGHT = 40.0
CAP_THICKNESS = 12.0
CORNER_FILLET = 0.8
CENTER_HOLE_DIAMETER = 20.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 30.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 6.0
RIB_PROTRUSION = 5.0
RELIEF_WIDTH = 30.0
RELIEF_HEIGHT = 20.0
RELIEF_DEPTH = 4.0
COUNTERSINK_DIA = 8.0
COUNTERSINK_ANGLE = 90.0

base = s3d.extrude("Base", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=CORNER_FILLET), CAP_THICKNESS)
s3d.hole(base, CENTER_HOLE_DIAMETER)
x_side = s3d.Frame((0, 0, CAP_THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(base, MOUNT_HOLE_DIA, on=[s3d.Frame((0, MOUNT_HOLE_SPACING / 2, CAP_THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((0, -MOUNT_HOLE_SPACING / 2, CAP_THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1))])
s3d.pocket(base, s3d.rect(RELIEF_WIDTH, RELIEF_HEIGHT), depth=RELIEF_DEPTH, on=base.face("top"))
s3d.hole(base, MOUNT_HOLE_DIA, on=x_side)
s3d.hole(base, MOUNT_HOLE_DIA, csk=(COUNTERSINK_DIA, COUNTERSINK_ANGLE), on=s3d.Frame((OUTER_WIDTH / 2, 0, CAP_THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1)))