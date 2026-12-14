import sand3d as s3d

COVER_WIDTH = 80.0
COVER_HEIGHT = 60.0
COVER_THICKNESS = 5.0
MARGIN_X = 10.0
MARGIN_Y = 10.0
HOLE_DIAMETER = 6.0
GRID_COLS = 7
GRID_ROWS = 5
FILLET_RADIUS = 1.0
BOSS_WIDTH = 20.0
BOSS_HEIGHT = 10.0
BOSS_EXTRA_HEIGHT = 2.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 2.0
RIB_SPACING = 15.0
TAB_WIDTH = 10.0
TAB_THICKNESS = 2.0
TAB_HEIGHT = 15.0

hole_spacing_x = (COVER_WIDTH - 2 * MARGIN_X) / (GRID_COLS - 1)
hole_spacing_y = (COVER_HEIGHT - 2 * MARGIN_Y) / (GRID_ROWS - 1)
num_ribs = int((COVER_WIDTH - 2 * MARGIN_X) // RIB_SPACING) + 1
plate = s3d.at(s3d.extrude("cover", s3d.rect(COVER_WIDTH, COVER_HEIGHT), COVER_THICKNESS), x=5, z=5)
s3d.fillet(plate, FILLET_RADIUS, edges="all")
boss = s3d.at(s3d.box("boss", BOSS_WIDTH, BOSS_HEIGHT, BOSS_EXTRA_HEIGHT), x=5, z=10)
s3d.join(plate, boss)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, COVER_HEIGHT, RIB_HEIGHT), on=s3d.grid(num_ribs, 1, RIB_SPACING).move(x=5), z=10)
s3d.join(plate, ribs)
tabs = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT), on=[s3d.Frame((-40, -COVER_HEIGHT / 4, 0)), s3d.Frame((-40, COVER_HEIGHT / 4, 0))])
s3d.join(plate, tabs)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(GRID_COLS, GRID_ROWS, hole_spacing_x, hole_spacing_y).move(x=5), depth=None)