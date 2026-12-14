import sand3d as s3d

HALF_WIDTH = 25
BASE_HEIGHT = 10
GROOVE_BOTTOM = 5
GROOVE_DEPTH = 25
HOLE_X_POSITIONS = [-16, -8, 0, 8, 16]
HOLE_RADII = [0.25, 0.5, 0.75, 1, 1.25]
HOLE_Z = 5

part = s3d.box("Part", 2 * HALF_WIDTH, 2 * HALF_WIDTH, BASE_HEIGHT)
front = s3d.Frame((0, -HALF_WIDTH, HOLE_Z), normal=(0, 1, 0))
s3d.hole(part, 2 * HOLE_RADII[0], on=front.move(x=HOLE_X_POSITIONS[0]), depth=2 * HALF_WIDTH)
s3d.hole(part, 2 * HOLE_RADII[1], on=front.move(x=HOLE_X_POSITIONS[1]), depth=2 * HALF_WIDTH)
s3d.hole(part, 2 * HOLE_RADII[2], on=front.move(x=HOLE_X_POSITIONS[2]), depth=2 * HALF_WIDTH)
s3d.hole(part, 2 * HOLE_RADII[3], on=front.move(x=HOLE_X_POSITIONS[3]), depth=2 * HALF_WIDTH)
s3d.hole(part, 2 * HOLE_RADII[4], on=front.move(x=HOLE_X_POSITIONS[4]), depth=2 * HALF_WIDTH)
recess = s3d.at(s3d.box("Recess", 2 * HALF_WIDTH + 2, GROOVE_DEPTH, BASE_HEIGHT - GROOVE_BOTTOM), y=-HALF_WIDTH + GROOVE_DEPTH / 2, z=GROOVE_BOTTOM)
s3d.cut(part, recess)