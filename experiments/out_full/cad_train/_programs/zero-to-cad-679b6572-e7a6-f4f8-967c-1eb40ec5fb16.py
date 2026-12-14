import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_HEIGHT = 8.0
OUTER_DIA = 70.0
INNER_DIA = 50.0
EDGE_CHAMFER = 1.0
FRAME_CHAMFER = 0.5
HOLE_DIAMETER = 3.0
HOLE_CLEARANCE = 0.5
HOLE_PATTERN_RADIUS = 30.0

TOTAL_HOLE_DIAMETER = HOLE_DIAMETER + 2 * HOLE_CLEARANCE
TOTAL_HEIGHT = BASE_THICKNESS + FRAME_HEIGHT
POCKET_EXTRA_DEPTH = 1.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=EDGE_CHAMFER), BASE_THICKNESS)
outer = s3d.at(s3d.extrude("frame", s3d.polygon(8, OUTER_DIA), FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.chamfer(outer, FRAME_CHAMFER, edges="side")
s3d.join(base, outer)
inner = s3d.at(s3d.extrude("pocket_tool", s3d.polygon(8, INNER_DIA), FRAME_HEIGHT + POCKET_EXTRA_DEPTH), z=BASE_THICKNESS)
s3d.chamfer(inner, FRAME_CHAMFER, edges="side")
s3d.cut(base, inner)
s3d.hole(base, TOTAL_HOLE_DIAMETER, on=s3d.ring(12, HOLE_PATTERN_RADIUS))