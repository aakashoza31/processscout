import sand3d as s3d

OVERALL_RADIUS = 35
BLOCK_HEIGHT = 60
BASE_THICKNESS = 6
POCKET_RADIUS = 10
POCKET_DEPTH = 20
FILLET_RADIUS = 2
HOLE_DIAMETER = 6
HOLE_OFFSET = 15
KEYSLOT_WIDTH = 8
KEYSLOT_DEPTH = 12
KEYSLOT_HEIGHT = 20
SLOT_WIDTH = 20
SLOT_DEPTH = 5

body = s3d.cylinder("Parametric housing", 2 * OVERALL_RADIUS, BLOCK_HEIGHT)
s3d.fillet(body, FILLET_RADIUS, edges="top bottom")
inner = s3d.cylinder("inner cavity", 2 * (OVERALL_RADIUS - BASE_THICKNESS), BLOCK_HEIGHT - BASE_THICKNESS)
s3d.cut(body, inner)
s3d.hole(body, 2 * POCKET_RADIUS, depth=POCKET_DEPTH, on=(0, 0))
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))
keyslot = s3d.at(s3d.box("radial keyslot cutter", KEYSLOT_WIDTH, KEYSLOT_HEIGHT, KEYSLOT_DEPTH + BASE_THICKNESS), x=OVERALL_RADIUS - BASE_THICKNESS / 2, z=BLOCK_HEIGHT - KEYSLOT_DEPTH - BASE_THICKNESS)
s3d.cut(body, keyslot)
slot = s3d.at(s3d.box("top slot cutter", SLOT_WIDTH, SLOT_DEPTH, SLOT_DEPTH + BASE_THICKNESS), z=BLOCK_HEIGHT - SLOT_DEPTH - BASE_THICKNESS)
s3d.cut(body, slot)