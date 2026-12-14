import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 50.0
THICKNESS = 10.0
WALL_THICKNESS = 5.0
SLOT_WIDTH = 12.0
SLOT_DEPTH = 8.0
BOLT_HOLE_DIAMETER = 4.0
BOLT_HOLE_COUNT = 4
BOLT_HOLE_SPACING = 12.0
CHAMFER = 1.0

base = s3d.box("Base", OUTER_WIDTH, OUTER_HEIGHT, THICKNESS)
slot = s3d.at(s3d.box("Slot tool", SLOT_WIDTH, SLOT_DEPTH, THICKNESS + 2 * CHAMFER), x=-OUTER_WIDTH / 2 + SLOT_WIDTH / 2, y=OUTER_HEIGHT / 2 - SLOT_DEPTH / 2, z=-CHAMFER)
s3d.cut(base, slot)
s3d.delete(slot)
inner_width = OUTER_WIDTH - 2 * WALL_THICKNESS
inner_height = OUTER_HEIGHT - 2 * WALL_THICKNESS
inner = s3d.at(s3d.box("Inner tool", inner_width, inner_height, THICKNESS + 2 * CHAMFER), x=-WALL_THICKNESS / 2, z=-CHAMFER)
s3d.cut(base, inner)
s3d.delete(inner)
s3d.chamfer(base, CHAMFER, edges="all")
hole_frames = [s3d.Frame((OUTER_WIDTH / 2 - WALL_THICKNESS / 2, -18, THICKNESS / 2), normal=(-1, 0, 0)), s3d.Frame((OUTER_WIDTH / 2 - WALL_THICKNESS / 2, -6, THICKNESS / 2), normal=(-1, 0, 0)), s3d.Frame((OUTER_WIDTH / 2 - WALL_THICKNESS / 2, 6, THICKNESS / 2), normal=(-1, 0, 0)), s3d.Frame((OUTER_WIDTH / 2 - WALL_THICKNESS / 2, 18, THICKNESS / 2), normal=(-1, 0, 0))]
s3d.hole(base, BOLT_HOLE_DIAMETER, depth=THICKNESS, on=hole_frames)