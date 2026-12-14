import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 5.0
OUTER_EDGE_FILLET = 2.0
OUTER_RADIUS = 30.0
FRAME_THICKNESS = 4.0
INNER_RADIUS = OUTER_RADIUS - FRAME_THICKNESS
FRAME_HEIGHT = 8.0
HOLE_DIAMETER = 4.0
HOLE_CIRCLE_RADIUS = 20.0
HOLE_COUNT = 6

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=OUTER_EDGE_FILLET), BASE_THICKNESS)
outer = s3d.at(s3d.extrude("outer_hex", s3d.polygon(6, OUTER_RADIUS), FRAME_HEIGHT), z=BASE_THICKNESS)
inner = s3d.at(s3d.extrude("inner_hex_tool", s3d.polygon(6, INNER_RADIUS), FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, outer)
s3d.cut(base, inner)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS))