import sand3d as s3d

LENGTH = 90.0
WIDTH = 20.0
THICKNESS = 4.0
RIDGE_WIDTH = 12.0
RIDGE_HEIGHT = 2.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 15.0
HOLE_EDGE_OFFSET = 10.0
CHAMFER = 0.8
SLOT_LENGTH = 30.0
SLOT_WIDTH = 6.0

base = s3d.extrude("base", s3d.rect(LENGTH, WIDTH, chamfer=CHAMFER), THICKNESS)
ridge = s3d.at(s3d.extrude("ridge", s3d.rect(RIDGE_WIDTH, RIDGE_HEIGHT, chamfer=CHAMFER), RIDGE_HEIGHT), z=THICKNESS)
s3d.join(base, ridge)
slot = s3d.at(s3d.extrude("slot tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, chamfer=CHAMFER), THICKNESS + 2 * RIDGE_HEIGHT), x=-LENGTH / 2 + SLOT_LENGTH / 2, z=-RIDGE_HEIGHT)
s3d.cut(base, slot)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(5, 1, HOLE_SPACING).move(x=-LENGTH / 2 + HOLE_EDGE_OFFSET + 2 * HOLE_SPACING), depth=THICKNESS + RIDGE_HEIGHT)