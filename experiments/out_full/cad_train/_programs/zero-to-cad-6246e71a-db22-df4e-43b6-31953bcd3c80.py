import sand3d as s3d

WIDTH = 60.0
LENGTH = 40.0
HEIGHT = 20.0
WALL_THICKNESS = 5.0
SLOT_WIDTH = 15.0
SLOT_DEPTH = 30.0
SLOT_CUT_DEPTH = 12.0
TAP_DIAMETER = 5.0
TAP_DEPTH = 10.0
CHAMFER = 1.0
FILLET_RADIUS = 1.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 8.0
RIB_SPACING = 12.0

body = s3d.box("Part", WIDTH, LENGTH, HEIGHT)
cavity = s3d.box("Bottom cavity", WIDTH - 2 * WALL_THICKNESS, LENGTH - 2 * WALL_THICKNESS, WALL_THICKNESS)
body = s3d.cut(body, cavity)
slot = s3d.box("Side slot", SLOT_WIDTH, SLOT_CUT_DEPTH, SLOT_DEPTH)
slot = s3d.at(slot, y=LENGTH / 2 - SLOT_CUT_DEPTH / 2, z=HEIGHT / 2 - SLOT_DEPTH / 2)
body = s3d.cut(body, slot)
s3d.hole(body, TAP_DIAMETER, depth=TAP_DEPTH, on=s3d.Frame((0, -LENGTH / 2, HEIGHT / 2), (0, -1, 0)))
s3d.chamfer(body, FILLET_RADIUS, angle=30)