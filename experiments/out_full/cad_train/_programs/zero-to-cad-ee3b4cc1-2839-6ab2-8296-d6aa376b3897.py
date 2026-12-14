import sand3d as s3d

COVER_WIDTH = 80.0
COVER_HEIGHT = 60.0
COVER_THICKNESS = 5.0
WALL_THICKNESS = 2.0
TAB_WIDTH = 10.0
TAB_HEIGHT = 20.0
BOSS_RADIUS = 3.0
BOSS_HEIGHT = 4.0
BOSS_ROWS = 3
BOSS_COLUMNS = 4
BOSS_SPACING_X = 15.0
BOSS_SPACING_Y = 12.0
CHAMFER_DISTANCE = 2.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 5.0
MOUNT_HOLE_COUNT = 3

outer = s3d.at(s3d.extrude("cover", s3d.rect(COVER_WIDTH, COVER_HEIGHT), COVER_THICKNESS), x=-TAB_WIDTH / 2)
tab = s3d.at(s3d.extrude("tab", s3d.rect(TAB_WIDTH, TAB_HEIGHT), COVER_THICKNESS), x=COVER_WIDTH / 2)
s3d.join(outer, tab)
cavity = s3d.at(s3d.extrude("underside cavity", s3d.rect(COVER_WIDTH - 2 * WALL_THICKNESS, COVER_HEIGHT - 2 * WALL_THICKNESS), COVER_THICKNESS - WALL_THICKNESS), x=-TAB_WIDTH / 2)
s3d.cut(outer, cavity)
s3d.chamfer(outer, CHAMFER_DISTANCE, angle=30)
bosses = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=COVER_THICKNESS - WALL_THICKNESS)
bosses = s3d.at(bosses, on=s3d.grid(BOSS_COLUMNS, BOSS_ROWS, BOSS_SPACING_X, BOSS_SPACING_Y).move(x=-TAB_WIDTH / 2))
s3d.join(outer, bosses)
hole_spacing_y = (COVER_HEIGHT - 2 * MOUNT_HOLE_OFFSET) / (MOUNT_HOLE_COUNT - 1)
side_holes = s3d.grid(1, MOUNT_HOLE_COUNT, 0, hole_spacing_y).move(x=COVER_WIDTH / 2 + TAB_WIDTH / 2, y=WALL_THICKNESS / 2, z=COVER_THICKNESS / 2 + MOUNT_HOLE_OFFSET)
s3d.hole(outer, MOUNT_HOLE_DIA, depth=COVER_WIDTH + TAB_WIDTH + 2 * WALL_THICKNESS, on=side_holes)