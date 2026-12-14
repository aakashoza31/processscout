import sand3d as s3d

OUTER_DIA = 100.0
INNER_DIA = 70.0
BASE_HEIGHT = 20.0
WALL_THICKNESS = 4.0
SLOT_WIDTH = 5.0
SLOT_DEPTH = 8.0
SLOT_COUNT = 12
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 2.0
CHAMFER_SIZE = 1.0

body = s3d.tube("Body", OUTER_DIA, INNER_DIA, BASE_HEIGHT)
cavity_outer = s3d.tube("Cavity cutter", OUTER_DIA - 2 * WALL_THICKNESS, INNER_DIA - 2 * (INNER_DIA / 2 - WALL_THICKNESS), BASE_HEIGHT - 2 * WALL_THICKNESS)
cavity_outer = s3d.at(cavity_outer, z=WALL_THICKNESS)
s3d.cut(body, cavity_outer)
slot = s3d.box("Slot cutter", SLOT_DEPTH, SLOT_WIDTH, BASE_HEIGHT)
slots = s3d.at(slot, on=s3d.ring(SLOT_COUNT, OUTER_DIA / 2 - SLOT_DEPTH / 2))
s3d.cut(body, slots)