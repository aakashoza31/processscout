import sand3d as s3d

WIDTH = 60.0
HEIGHT = 30.0
THICKNESS = 8.0
SLOT_WIDTH = 10.0
SLOT_DEPTH = 20.0
HOLE_DIA = 4.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 15.0
CHAMFER = 1.0

part = s3d.box("Part", WIDTH, HEIGHT, THICKNESS)
slot = s3d.at(s3d.box("Slot", SLOT_WIDTH, SLOT_DEPTH, THICKNESS + 2 * CHAMFER), y=-HEIGHT / 2 + SLOT_DEPTH / 2, z=-CHAMFER)
s3d.cut(part, slot)
s3d.hole(part, HOLE_DIA, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y))
s3d.chamfer(part, CHAMFER, angle=1.0)