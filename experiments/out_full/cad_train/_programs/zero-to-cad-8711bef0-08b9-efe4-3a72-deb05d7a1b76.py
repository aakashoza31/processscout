import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 45.0
THICKNESS = 10.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 2.0
CHAMFER_ANGLE_DEG = 30.0
HOLE_DIAMETER = 5.0
HOLE_CENTER_OFFSET = 2.0
RIB_WIDTH = 6.0
RIB_HEIGHT = THICKNESS
RIB_LENGTH = OUTER_DIAMETER - 2 * HOLE_CENTER_OFFSET - 2 * GROOVE_WIDTH

outer_top_radius = OUTER_DIAMETER / 2 - THICKNESS * math.tan(math.radians(CHAMFER_ANGLE_DEG))
groove_outer_radius = outer_top_radius - GROOVE_WIDTH
groove_inner_radius = groove_outer_radius - GROOVE_WIDTH
hole_radius = groove_outer_radius - HOLE_CENTER_OFFSET

body = s3d.extrude("tapered_ring", s3d.circle(OUTER_DIAMETER), THICKNESS, taper=CHAMFER_ANGLE_DEG)
s3d.hole(body, INNER_DIAMETER)
groove = s3d.tube("groove_cutter", 2 * groove_outer_radius, 2 * groove_inner_radius, GROOVE_DEPTH + GROOVE_DEPTH)
groove = s3d.at(groove, z=THICKNESS - GROOVE_DEPTH / 2 - (GROOVE_DEPTH + GROOVE_DEPTH) / 2)
s3d.cut(body, groove)
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(4, hole_radius))

rib = s3d.at(s3d.box("first_rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), z=THICKNESS)
s3d.join(body, rib)
second_rib = s3d.at(s3d.box("second_rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=THICKNESS + RIB_HEIGHT)
s3d.join(body, second_rib)