import sand3d as s3d
import math

HEX_FLAT_TO_FLAT = 80.0
HEX_HEIGHT = 30.0
WALL_THICKNESS = 2.0
CHAMFER_DIST = 1.5
HOLE_DIAMETER = 5.0
COUNTERBORE_DIAMETER = 10.0
COUNTERBORE_DEPTH = 4.0
HOLE_PATTERN_RADIUS = 30.0
HOLE_PATTERN_COUNT = 6

outer = s3d.extrude("Hexagonal shell", s3d.polygon(6, HEX_FLAT_TO_FLAT / math.cos(math.pi / 6)), HEX_HEIGHT)
s3d.chamfer(outer, CHAMFER_DIST, edges="side")
inner = s3d.at(s3d.extrude("Interior cavity", s3d.polygon(6, (HEX_FLAT_TO_FLAT - 2 * WALL_THICKNESS) / math.cos(math.pi / 6)), HEX_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.chamfer(inner, CHAMFER_DIST, edges="side")
s3d.cut(outer, inner)
s3d.hole(outer, HOLE_DIAMETER, on=s3d.ring(HOLE_PATTERN_COUNT, HOLE_PATTERN_RADIUS))
cbore = s3d.cylinder("Counterbore tool", COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH)
cbore = s3d.at(cbore, z=HEX_HEIGHT - COUNTERBORE_DEPTH)
s3d.cut(outer, s3d.at(cbore, on=s3d.ring(HOLE_PATTERN_COUNT, HOLE_PATTERN_RADIUS)))