import sand3d as s3d

OUTER_SIZE = 60.0
TUBE_LENGTH = 100.0
WALL_THICKNESS = 5.0
SLOT_WIDTH = 12.0
SLOT_DEPTH = WALL_THICKNESS
CHAMFER_SIZE = 1.0

body = s3d.box("SquareTube", OUTER_SIZE, OUTER_SIZE, TUBE_LENGTH)
s3d.pocket(body, s3d.rect(OUTER_SIZE - 2 * WALL_THICKNESS, OUTER_SIZE - 2 * WALL_THICKNESS), depth=TUBE_LENGTH - WALL_THICKNESS, on=body.face("top"))
slot_cutter = s3d.box("SlotCutter", SLOT_DEPTH + CHAMFER_SIZE + WALL_THICKNESS, SLOT_WIDTH, TUBE_LENGTH)
slot_cutter = s3d.at(slot_cutter, x=OUTER_SIZE / 2 - SLOT_DEPTH + (SLOT_DEPTH + CHAMFER_SIZE + WALL_THICKNESS) / 2)
s3d.cut(body, slot_cutter)
s3d.chamfer(body, CHAMFER_SIZE, edges="side")