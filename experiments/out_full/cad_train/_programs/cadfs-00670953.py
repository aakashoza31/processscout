import sand3d as s3d

OUTER_WIDTH = 52.0
OUTER_HEIGHT = 42.0
INNER_WIDTH = 42.0
INNER_HEIGHT = 32.0
THICKNESS = 3.0
BASE_Z = 25.0
OUTER_CORNER_RADIUS = 5.0
INNER_CORNER_CHAMFER = 1.0
HOLE_RADIUS = 0.75
HOLE_X = -22.52
HOLE_Y = -17.52
EDGE_CHAMFER = 0.1

frame = s3d.extrude("Frame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=OUTER_CORNER_RADIUS), THICKNESS)
opening = s3d.extrude("Opening", s3d.rect(INNER_WIDTH, INNER_HEIGHT, chamfer=INNER_CORNER_CHAMFER), THICKNESS + 2)
frame = s3d.cut(frame, s3d.at(opening, z=-1))
s3d.hole(frame, HOLE_RADIUS * 2, on=(HOLE_X, HOLE_Y))
s3d.chamfer(frame, EDGE_CHAMFER, angle=30)