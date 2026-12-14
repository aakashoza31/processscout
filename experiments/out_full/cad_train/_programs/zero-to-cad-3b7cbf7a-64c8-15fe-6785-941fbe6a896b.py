import sand3d as s3d

CLIP_LENGTH = 80.0
CLIP_WIDTH = 40.0
CLIP_THICKNESS = 3.0
WALL_THICKNESS = 2.0
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 12.0
SLOT_ROWS = 3
SLOT_COLS = 5
SLOT_SPACING_X = 10.0
SLOT_SPACING_Y = 15.0
INTERIOR_FILLET_RADIUS = 0.8
OUTER_CHAMFER = 0.5

plate = s3d.extrude("Clip", s3d.rect(CLIP_LENGTH, CLIP_WIDTH), CLIP_THICKNESS)
s3d.chamfer(plate, OUTER_CHAMFER, edges="top")
slot_tool = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), CLIP_THICKNESS * 2)
slot_tools = s3d.at(slot_tool, z=-CLIP_THICKNESS / 2, on=s3d.grid(SLOT_COLS, SLOT_ROWS, SLOT_SPACING_X, SLOT_SPACING_Y))
s3d.cut(plate, slot_tools)
pocket_width = CLIP_LENGTH - 2 * WALL_THICKNESS
pocket_height = CLIP_WIDTH - WALL_THICKNESS
pocket_tool = s3d.extrude("pocket cutter", s3d.rect(pocket_width, pocket_height), CLIP_THICKNESS * 2)
pocket_tool = s3d.at(pocket_tool, y=-CLIP_WIDTH / 2 + WALL_THICKNESS / 2, z=-CLIP_THICKNESS / 2)
s3d.cut(plate, pocket_tool)
