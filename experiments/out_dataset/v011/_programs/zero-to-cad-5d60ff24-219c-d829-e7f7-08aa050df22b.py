import sand3d as s3d
import math
OUTER_DIAMETER = 30.0
INNER_DIAMETER = 5.0
THICKNESS = 5.0
KNURL_DEPTH = 0.5
KNURL_WIDTH = 1.0
KNURL_ANGLE_SPACING = 10.0
CHAMFER_SIZE = 0.3
SET_SCREW_DIAMETER = 2.0
SET_SCREW_HEAD_DIAMETER = 4.0
SET_SCREW_HEAD_DEPTH = 1.0
SET_SCREW_ANGLE = 45.0
KEYWAY_WIDTH = 3.0
KEYWAY_DEPTH = 2.0
KEYWAY_ANGLE = 0.0
KEYWAY_EXTRUDE = THICKNESS - 1.0

collar = s3d.extrude("Collar", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.hole(collar, INNER_DIAMETER)
s3d.chamfer(collar, CHAMFER_SIZE, edges="top")
knurl_tool = s3d.cylinder("knurl cutter", KNURL_WIDTH, KNURL_DEPTH)
knurl_frames = s3d.ring(int(360 / KNURL_ANGLE_SPACING), OUTER_DIAMETER / 2 - KNURL_DEPTH / 2).move(z=THICKNESS / 2 + KNURL_DEPTH / 2)
s3d.cut(collar, s3d.at(knurl_tool, on=knurl_frames))
hole_center_radius = INNER_DIAMETER / 2 + (OUTER_DIAMETER - INNER_DIAMETER) / 4
screw_frame = s3d.Frame((hole_center_radius * math.cos(math.radians(SET_SCREW_ANGLE)), hole_center_radius * math.sin(math.radians(SET_SCREW_ANGLE)), 0))
s3d.hole(collar, SET_SCREW_DIAMETER, on=screw_frame, depth=THICKNESS + 2 * CHAMFER_SIZE, cbore=(SET_SCREW_HEAD_DIAMETER, SET_SCREW_HEAD_DEPTH))
keyway = s3d.at(s3d.box("keyway cutter", KEYWAY_DEPTH, KEYWAY_WIDTH, KEYWAY_EXTRUDE), x=OUTER_DIAMETER / 2 - KEYWAY_DEPTH / 2, z=0.5)
s3d.cut(collar, keyway)