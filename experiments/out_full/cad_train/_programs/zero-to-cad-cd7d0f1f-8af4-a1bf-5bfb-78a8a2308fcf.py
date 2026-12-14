import sand3d as s3d
import math

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 30.0
BRACKET_THICKNESS = 10.0
NOTCH_WIDTH = 12.0
NOTCH_DEPTH = 6.0
RIB_EXTRA_THICKNESS = 5.0
RIB_WIDTH = 12.0
RIB_LENGTH = BRACKET_LENGTH - 20.0
RIB_TIP_LENGTH = 10.0
SET_SCREW_HOLE_D = 4.0
SET_SCREW_HOLE_DEPTH = 8.0
MOUNT_HOLE_D = 5.0
MOUNT_HOLE_SPACING = 30.0
MOUNT_HOLE_OFFSET = 15.0
CHAMFER_SIZE = 0.5

half_len = BRACKET_LENGTH / 2
half_wid = BRACKET_WIDTH / 2
base = s3d.extrude("Bracket", s3d.poly([(-half_len, -half_wid), (half_len, -half_wid), (half_len, half_wid - NOTCH_DEPTH), (half_len - NOTCH_WIDTH, half_wid - NOTCH_DEPTH), (half_len - NOTCH_WIDTH, half_wid), (-half_len, half_wid)]), BRACKET_THICKNESS)
rib = s3d.extrude("Rib", s3d.poly([(-RIB_LENGTH / 2, -RIB_WIDTH / 2), (RIB_LENGTH / 2, -RIB_WIDTH / 2), (RIB_LENGTH / 2 + RIB_TIP_LENGTH, 0), (RIB_LENGTH / 2, RIB_WIDTH / 2), (-RIB_LENGTH / 2, RIB_WIDTH / 2)]), BRACKET_THICKNESS + RIB_EXTRA_THICKNESS)
s3d.join(base, rib)
s3d.hole(base, SET_SCREW_HOLE_D, on=(-BRACKET_LENGTH / 2 + 20, 0, BRACKET_THICKNESS + RIB_EXTRA_THICKNESS), depth=SET_SCREW_HOLE_DEPTH)
s3d.hole(base, MOUNT_HOLE_D, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(x=-BRACKET_LENGTH / 2 + MOUNT_HOLE_OFFSET + MOUNT_HOLE_SPACING / 2), depth=BRACKET_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, angle=30)