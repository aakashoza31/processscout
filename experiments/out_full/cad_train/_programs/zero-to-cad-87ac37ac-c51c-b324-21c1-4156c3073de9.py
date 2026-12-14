import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
BASE_FILLET_RADIUS = 1.5
FRAME_OUTER_DIAMETER = 40.0
FRAME_HEIGHT = 10.0
FRAME_THICKNESS = 3.0
FRAME_FILLET_RADIUS = 0.8
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 6.0
HOLE_SPACING = 12.0
NUMBER_OF_HOLES = 6

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_THICKNESS)
s3d.chamfer(base, BASE_FILLET_RADIUS, edges="side")
frame = s3d.extrude("frame", s3d.polygon(6, FRAME_OUTER_DIAMETER), FRAME_HEIGHT)
s3d.chamfer(frame, FRAME_FILLET_RADIUS, edges="side")
frame = s3d.at(frame, z=BASE_THICKNESS)
s3d.join(base, frame)
opening = s3d.extrude("opening", s3d.polygon(6, FRAME_OUTER_DIAMETER - 2 * FRAME_THICKNESS), FRAME_HEIGHT)
opening = s3d.at(opening, z=BASE_THICKNESS)
s3d.cut(base, opening)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(NUMBER_OF_HOLES, 1, HOLE_SPACING).move(z=BASE_THICKNESS + FRAME_HEIGHT))