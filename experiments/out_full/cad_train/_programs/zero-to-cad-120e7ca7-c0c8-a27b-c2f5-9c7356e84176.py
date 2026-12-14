import sand3d as s3d
CLAMP_LENGTH = 80
CLAMP_WIDTH = 40
CLAMP_HEIGHT = 15
WALL_THICKNESS = 4
SLOT_WIDTH = 6
SLOT_LENGTH = 30
HOLE_DIAMETER = 3.2
HOLE_SPACING = 25
EDGE_CHAMFER = 1
body = s3d.extrude("Clamp", s3d.rect(CLAMP_LENGTH, CLAMP_WIDTH), CLAMP_HEIGHT)
inner = s3d.extrude("Inner opening", s3d.rect(CLAMP_LENGTH - 2 * WALL_THICKNESS, CLAMP_WIDTH - 2 * WALL_THICKNESS), CLAMP_HEIGHT)
s3d.cut(body, inner)
slot_depth = CLAMP_HEIGHT + 2 * WALL_THICKNESS
slot = s3d.at(s3d.box("Slot", SLOT_LENGTH, slot_depth, SLOT_WIDTH), y=CLAMP_WIDTH / 2 - slot_depth / 2, z=-SLOT_WIDTH / 2)
s3d.cut(body, slot)
s3d.chamfer(body, EDGE_CHAMFER, edges="side")