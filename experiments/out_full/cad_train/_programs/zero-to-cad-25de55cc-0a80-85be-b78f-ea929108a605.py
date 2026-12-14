import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
CHAMFER_SIZE = 0.5
FRAME_OUTER_LENGTH = 70.0
FRAME_OUTER_WIDTH = 50.0
FRAME_HEIGHT = 10.0
FRAME_WALL_THICKNESS = 5.0
HOLE_RADIUS = 2.0
HOLE_DEPTH = 8.0
FILLET_RADIUS = 0.2
HOLE_SPACING_X = 24.0
HOLE_SPACING_Y = 12.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
frame = s3d.extrude("frame", s3d.rect(FRAME_OUTER_LENGTH, FRAME_OUTER_WIDTH), FRAME_HEIGHT)
frame = s3d.at(frame, z=BASE_THICKNESS)
s3d.join(base, frame)
opening = s3d.extrude("opening", s3d.rect(FRAME_OUTER_LENGTH - 2 * FRAME_WALL_THICKNESS, FRAME_OUTER_WIDTH - 2 * FRAME_WALL_THICKNESS), FRAME_HEIGHT + BASE_THICKNESS)
opening = s3d.at(opening, z=BASE_THICKNESS)
s3d.cut(base, opening)
holes = s3d.grid(2, 2, HOLE_SPACING_X * 2, HOLE_SPACING_Y * 2)
holes2 = s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y * 4).move(y=0)
s3d.hole(base, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=holes)
s3d.hole(base, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=holes2)
s3d.soften(base, FILLET_RADIUS, angle=89)
