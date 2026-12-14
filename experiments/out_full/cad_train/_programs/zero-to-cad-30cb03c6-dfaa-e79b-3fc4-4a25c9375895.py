import sand3d as s3d
import math

OUTER_RADIUS = 30.0
INNER_RADIUS = 20.0
AXIAL_LENGTH = 15.0
RIB_EXTRA = 3.0
RIB_HEIGHT = 5.0
SPLIT_GAP_WIDTH = 4.0
SPLIT_GAP_CLEARANCE = 0.5
SET_SCREW_DIAMETER = 2.5
SET_SCREW_HEAD_DIAMETER = 5.0
SET_SCREW_HEAD_ANGLE = 90
SET_SCREW_SPACING = 8.0
CHAMFER = 0.5

gap_depth = (OUTER_RADIUS - INNER_RADIUS) - 2 * SPLIT_GAP_CLEARANCE
gap_center_x = INNER_RADIUS + SPLIT_GAP_CLEARANCE + gap_depth / 2
gap_center_y = -gap_depth / 2
screw_radius = SET_SCREW_DIAMETER / 2
head_radius = SET_SCREW_HEAD_DIAMETER / 2
cutter_depth = OUTER_RADIUS - INNER_RADIUS + CHAMFER * 2
csk_depth = (head_radius - screw_radius) / math.tan(math.radians(SET_SCREW_HEAD_ANGLE / 2))

ring = s3d.revolve("ClampRing", [
    (INNER_RADIUS, 0),
    (OUTER_RADIUS, 0),
    (OUTER_RADIUS, AXIAL_LENGTH / 2 - RIB_HEIGHT / 2),
    (OUTER_RADIUS + RIB_EXTRA, AXIAL_LENGTH / 2 - RIB_HEIGHT / 2),
    (OUTER_RADIUS + RIB_EXTRA, AXIAL_LENGTH / 2 + RIB_HEIGHT / 2),
    (OUTER_RADIUS, AXIAL_LENGTH / 2 + RIB_HEIGHT / 2),
    (OUTER_RADIUS, AXIAL_LENGTH),
    (INNER_RADIUS, AXIAL_LENGTH),
])
s3d.chamfer(ring, CHAMFER, edges="all")
gap = s3d.at(s3d.box("gap", SPLIT_GAP_WIDTH, gap_depth, AXIAL_LENGTH), x=gap_center_x, y=gap_center_y)
s3d.cut(ring, gap)
hole_frames = [
    s3d.Frame((INNER_RADIUS, 0, AXIAL_LENGTH / 2 - SET_SCREW_SPACING / 2), normal=(1, 0, 0)),
    s3d.Frame((INNER_RADIUS, 0, AXIAL_LENGTH / 2 + SET_SCREW_SPACING / 2), normal=(1, 0, 0)),
]
s3d.hole(ring, SET_SCREW_DIAMETER, depth=cutter_depth, on=hole_frames, csk=(SET_SCREW_HEAD_DIAMETER, SET_SCREW_HEAD_ANGLE))