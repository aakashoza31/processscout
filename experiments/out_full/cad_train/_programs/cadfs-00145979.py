import sand3d as s3d

OUTER_HALF_LENGTH = 950
OUTER_HALF_WIDTH = 400
INNER_HALF_LENGTH = 910
INNER_HALF_WIDTH = 360
FRAME_THICKNESS = OUTER_HALF_LENGTH - INNER_HALF_LENGTH
SOLID_DEPTH = 25
CROSSBAR_HALF_WIDTH = 20
HOLE_RADIUS = 5
HOLE_X_OFFSET = 750
HOLE_Y_OFFSET = 12.5

part = s3d.extrude("upper rail", s3d.rect(2 * OUTER_HALF_LENGTH, FRAME_THICKNESS), SOLID_DEPTH)
s3d.at(part, y=OUTER_HALF_WIDTH - FRAME_THICKNESS / 2)
bottom = s3d.extrude("bottom rail", s3d.rect(2 * OUTER_HALF_LENGTH, FRAME_THICKNESS), SOLID_DEPTH)
s3d.at(bottom, y=-OUTER_HALF_WIDTH + FRAME_THICKNESS / 2)
s3d.join(part, bottom)
left = s3d.extrude("left rail", s3d.rect(FRAME_THICKNESS, 2 * INNER_HALF_WIDTH), SOLID_DEPTH)
s3d.at(left, x=-OUTER_HALF_LENGTH + FRAME_THICKNESS / 2)
s3d.join(part, left)
right = s3d.extrude("right rail", s3d.rect(FRAME_THICKNESS, 2 * INNER_HALF_WIDTH), SOLID_DEPTH)
s3d.at(right, x=OUTER_HALF_LENGTH - FRAME_THICKNESS / 2)
s3d.join(part, right)
vertical = s3d.extrude("vertical crossbar", s3d.rect(2 * CROSSBAR_HALF_WIDTH, 2 * INNER_HALF_WIDTH), SOLID_DEPTH)
s3d.join(part, vertical)
horizontal = s3d.extrude("horizontal crossbar", s3d.rect(2 * INNER_HALF_LENGTH, 2 * CROSSBAR_HALF_WIDTH), SOLID_DEPTH)
s3d.join(part, horizontal)
s3d.hole(part, 2 * HOLE_RADIUS, on=s3d.grid(2, 1, 2 * HOLE_X_OFFSET).move(y=HOLE_Y_OFFSET))