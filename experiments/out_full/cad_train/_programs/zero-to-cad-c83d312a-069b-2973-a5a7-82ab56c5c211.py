import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 60.0
COVER_THICKNESS = 5.0
WALL_THICKNESS = 3.0
LIP_HEIGHT = 1.0
MOUNT_HOLE_D = 4.0
MOUNT_OFFSET = WALL_THICKNESS + 2.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = COVER_THICKNESS - LIP_HEIGHT - 1.0
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 12.0
SLOT_SPACING_X = 10.0
SLOT_SPACING_Y = 15.0
SLOT_MARGIN = WALL_THICKNESS + 2.0
CHAMFER_DIST = 0.5

inner_width = OUTER_WIDTH - 2 * WALL_THICKNESS
inner_height = OUTER_HEIGHT - 2 * WALL_THICKNESS
inner_cut_depth = COVER_THICKNESS - LIP_HEIGHT
cols = int((inner_width - 2 * SLOT_MARGIN) // SLOT_SPACING_X) + 1
rows = int((inner_height - 2 * SLOT_MARGIN) // SLOT_SPACING_Y) + 1

cover = s3d.box("cover", OUTER_WIDTH, OUTER_HEIGHT, COVER_THICKNESS)
s3d.hole(cover, MOUNT_HOLE_D, on=s3d.grid(2, 2, OUTER_WIDTH - 2 * MOUNT_OFFSET, OUTER_HEIGHT - 2 * MOUNT_OFFSET))
s3d.pocket(cover, s3d.rect(inner_width, inner_height), depth=COVER_THICKNESS + inner_cut_depth, on=cover.face("top"))
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=LIP_HEIGHT)
s3d.join(cover, boss)
s3d.chamfer(cover, CHAMFER_DIST, edges="top", angle=30)
slots = s3d.grid(cols, rows, SLOT_SPACING_X, SLOT_SPACING_Y).move(x=-inner_width / 2 + SLOT_MARGIN, y=-inner_height / 2 + SLOT_MARGIN)
slot_tool = s3d.extrude("slot", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), COVER_THICKNESS + 2 * COVER_THICKNESS)
slot_tools = s3d.at(slot_tool, on=slots, z=-COVER_THICKNESS)
s3d.cut(cover, slot_tools)