import sand3d as s3d

BRACKET_LENGTH = 60
BRACKET_WIDTH = 40
BRACKET_THICKNESS = 8
WALL_THICKNESS = 2
POCKET_MARGIN = 5
SLOT_WIDTH = 2
SLOT_HEIGHT = 6
SLOT_SPACING_X = 8
SLOT_SPACING_Y = 10
MOUNT_HOLE_DIA = 5
CHAMFER_SIZE = 0.5

outer = s3d.extrude("Bracket", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH, chamfer=CHAMFER_SIZE), BRACKET_THICKNESS)
cavity = s3d.at(s3d.extrude("Cavity tool", s3d.rect(BRACKET_LENGTH - 2 * WALL_THICKNESS, BRACKET_WIDTH - 2 * WALL_THICKNESS, chamfer=CHAMFER_SIZE), BRACKET_THICKNESS), z=BRACKET_THICKNESS - (BRACKET_THICKNESS - WALL_THICKNESS))
outer = s3d.cut(outer, cavity)
slots = s3d.at(s3d.box("Vent slot tool", SLOT_WIDTH, SLOT_HEIGHT, WALL_THICKNESS + 1), z=-0.5)
outer = s3d.cut(outer, s3d.at(slots, on=s3d.grid(6, 3, SLOT_SPACING_X, SLOT_SPACING_Y)))
side_tool = s3d.at(s3d.cylinder("Side scallop tool", MOUNT_HOLE_DIA, BRACKET_LENGTH + 1), x=-(BRACKET_LENGTH + 1) / 2, y=BRACKET_WIDTH / 2, z=BRACKET_THICKNESS / 2, ry=90)
outer = s3d.cut(outer, side_tool, s3d.at(s3d.copy(side_tool), y=-BRACKET_WIDTH / 2))