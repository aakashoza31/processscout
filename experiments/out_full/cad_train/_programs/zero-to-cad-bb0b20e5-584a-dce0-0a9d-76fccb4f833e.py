import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 30.0
BASE_THICKNESS = 6.0
LEVER_LENGTH = 40.0
LEVER_WIDTH = 12.0
LEVER_THICKNESS = BASE_THICKNESS
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 8.0

outline = s3d.poly([(-BASE_LENGTH / 2, -BASE_WIDTH / 2), (BASE_LENGTH / 2, -BASE_WIDTH / 2), (BASE_LENGTH / 2, -LEVER_WIDTH / 2), (BASE_LENGTH / 2 + LEVER_LENGTH, -LEVER_WIDTH / 2), (BASE_LENGTH / 2 + LEVER_LENGTH, LEVER_WIDTH / 2), (BASE_LENGTH / 2, LEVER_WIDTH / 2), (BASE_LENGTH / 2, BASE_WIDTH / 2), (-BASE_LENGTH / 2, BASE_WIDTH / 2)])
plate = s3d.extrude("base and lever", outline, BASE_THICKNESS)
plate = s3d.at(plate, x=-LEVER_LENGTH / 2)
s3d.hole(plate, 16.0, on=( -LEVER_LENGTH / 2, 0))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * HOLE_OFFSET).move(x=-LEVER_LENGTH / 2))
opening = s3d.extrude("lever opening tool", s3d.rect(LEVER_LENGTH - 4.0, LEVER_WIDTH - 2.0), BASE_THICKNESS + 2.0)
opening = s3d.at(opening, x=BASE_LENGTH / 2 + LEVER_LENGTH / 2 - LEVER_LENGTH / 2, z=-1.0)
s3d.cut(plate, opening)