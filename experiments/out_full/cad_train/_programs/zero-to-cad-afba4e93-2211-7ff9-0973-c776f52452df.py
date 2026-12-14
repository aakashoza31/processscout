import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 30.0
OUTER_HEIGHT = 20.0
OUTER_CHAMFER = 1.0
CAVITY_DIAMETER = 40.0
CAVITY_HEIGHT = 15.0
SLOT_WIDTH = 12.0
SLOT_DEPTH = 10.0
SLOT_MARGIN = 5.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 50.0

part = s3d.extrude("XMountSocket", s3d.rect(OUTER_WIDTH, OUTER_DEPTH, chamfer=OUTER_CHAMFER), OUTER_HEIGHT)
s3d.hole(part, CAVITY_DIAMETER, depth=CAVITY_HEIGHT, on=s3d.Frame((0, 0, OUTER_HEIGHT / 2), normal=(0, 0, -1)))
s3d.pocket(part, s3d.rect(OUTER_WIDTH - 2 * SLOT_MARGIN, SLOT_WIDTH), depth=SLOT_DEPTH, on=part.face("top").move(y=OUTER_DEPTH / 2 - SLOT_MARGIN))
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING).move(z=OUTER_HEIGHT / 2).turn(rx=90))