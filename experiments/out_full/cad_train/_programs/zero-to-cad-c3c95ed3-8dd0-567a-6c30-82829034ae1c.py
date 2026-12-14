import sand3d as s3d

BLOCK_WIDTH = 80
BLOCK_DEPTH = 60
BLOCK_HEIGHT = 30
BOSS_RADIUS = 8
SHELL_THICKNESS = 2
CHAMFER_SIZE = 0.5
SLOT_LENGTH = 20
SLOT_WIDTH = 4
SLOT_SPACING = 6
SLOT_COUNT = 7

body = s3d.extrude("Body", s3d.rect(BLOCK_WIDTH, BLOCK_DEPTH, chamfer=CHAMFER_SIZE), BLOCK_HEIGHT)
cavity = s3d.at(s3d.box("Interior cavity", BLOCK_WIDTH - 2 * SHELL_THICKNESS, BLOCK_DEPTH - 2 * SHELL_THICKNESS, BLOCK_HEIGHT - 2 * SHELL_THICKNESS), z=SHELL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, 2 * BOSS_RADIUS)
cutter_depth = SHELL_THICKNESS + CHAMFER_SIZE
slot_plane = s3d.Frame((BLOCK_WIDTH / 2 - SHELL_THICKNESS - cutter_depth / 2, 0, BLOCK_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1))
slot_tools = s3d.at(s3d.extrude("Side slots", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), cutter_depth), on=s3d.grid(1, SLOT_COUNT, 0, SLOT_SPACING, on=slot_plane))
s3d.cut(body, slot_tools)