import sand3d as s3d

COVER_LENGTH = 80.0
COVER_WIDTH = 60.0
COVER_THICKNESS = 5.0
HOLE_DIAMETER = 2.0
HOLE_ROWS = 4
HOLE_COLS = 6
HOLE_SPACING_X = 10.0
HOLE_SPACING_Y = 10.0
EDGE_FILLET_RADIUS = 1.0
TAB_WIDTH = 8.0
TAB_LENGTH = 12.0
SLOT_WIDTH = 5.0
SLOT_SPACING = 15.0
BOSS_DIAMETER = 10.0
BOSS_HEIGHT = 3.0
BOSS_EMBED = 1.5

cover = s3d.extrude("cover", s3d.rect(COVER_LENGTH, COVER_WIDTH), COVER_THICKNESS)
tabs = s3d.at(s3d.extrude("tab", s3d.rect(TAB_LENGTH, TAB_WIDTH), COVER_THICKNESS), on=s3d.grid(1, 2, 0, COVER_WIDTH + TAB_WIDTH))
side_tabs = s3d.at(s3d.extrude("side tab", s3d.rect(TAB_WIDTH, TAB_LENGTH), COVER_THICKNESS), on=s3d.grid(2, 1, COVER_LENGTH + TAB_WIDTH, 0))
s3d.join(cover, tabs, side_tabs)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=COVER_THICKNESS - BOSS_EMBED)
s3d.join(cover, boss)
slot_top = COVER_THICKNESS / 2 + BOSS_HEIGHT - BOSS_EMBED + COVER_THICKNESS / 2
slot_tool = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_WIDTH), 2 * COVER_THICKNESS), z=slot_top - 2 * COVER_THICKNESS)
slot_frames = [s3d.Frame((x * SLOT_SPACING, y * SLOT_SPACING, 0)) for x in (-2, -1, 0, 1) for y in (-1, 0, 1) if (x, y) != (0, 0)]
s3d.cut(cover, s3d.at(slot_tool, on=slot_frames))
hole_frames = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=-(HOLE_COLS - 1) * HOLE_SPACING_X / 2, y=-(HOLE_ROWS - 1) * HOLE_SPACING_Y / 2)
s3d.hole(cover, HOLE_DIAMETER, on=hole_frames, depth=COVER_THICKNESS)
s3d.fillet(cover, EDGE_FILLET_RADIUS, edges="side")