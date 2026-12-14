import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
LOFT_HEIGHT = 20.0
LOFT_TOP_LENGTH = 70.0
LOFT_TOP_WIDTH = 50.0
HEX_OUTER_FLAT = 60.0
HEX_FRAME_THICKNESS = 3.0
HEX_FRAME_HEIGHT = 10.0
SCREW_HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0
CHAMFER_SIZE = 1.0

base = s3d.loft("Result",
    s3d.at(s3d.rect(BASE_LENGTH, BASE_WIDTH), z=0),
    s3d.at(s3d.rect(LOFT_TOP_LENGTH, LOFT_TOP_WIDTH), z=LOFT_HEIGHT))
outer_radius = HEX_OUTER_FLAT / (2 * math.cos(math.pi / 6))
inner_flat = HEX_OUTER_FLAT - 2 * HEX_FRAME_THICKNESS
inner_radius = inner_flat / (2 * math.cos(math.pi / 6))
outer = s3d.at(s3d.extrude("hex_outer", s3d.polygon(6, outer_radius), HEX_FRAME_HEIGHT), z=LOFT_HEIGHT)
inner = s3d.at(s3d.extrude("hex_inner", s3d.polygon(6, inner_radius), HEX_FRAME_HEIGHT), z=LOFT_HEIGHT)
frame = s3d.cut(outer, inner)
s3d.chamfer(frame, CHAMFER_SIZE, edges="side")
s3d.join(base, frame)
s3d.hole(base, SCREW_HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y))