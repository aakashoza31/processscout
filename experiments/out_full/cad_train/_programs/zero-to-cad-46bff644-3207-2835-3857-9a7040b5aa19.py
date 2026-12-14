import sand3d as s3d

TAB_LENGTH = 80.0
TAB_WIDTH = 30.0
TAB_THICKNESS = 12.0
HOOK_DEPTH = 18.0
HOOK_RADIUS = 10.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 8.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 6.0
RIB_SPACING = 12.0

plate = s3d.at(s3d.box("tab", TAB_LENGTH, TAB_WIDTH, TAB_THICKNESS), x=-HOOK_DEPTH / 2)
hook = s3d.at(s3d.box("hook", HOOK_DEPTH, 2 * HOOK_RADIUS, TAB_THICKNESS), x=TAB_LENGTH / 2)
s3d.fillet(hook, FILLET_RADIUS)
s3d.join(plate, hook)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, TAB_LENGTH - 2 * HOLE_OFFSET, TAB_WIDTH - 2 * HOLE_OFFSET).move(x=-HOOK_DEPTH / 2))
relief = s3d.at(s3d.box("relief tool", TAB_LENGTH - 2 * HOLE_OFFSET, TAB_WIDTH - 2 * HOLE_OFFSET, TAB_THICKNESS + 2), x=-HOOK_DEPTH / 2, z=-TAB_THICKNESS / 2 + 1)
s3d.cut(plate, relief)