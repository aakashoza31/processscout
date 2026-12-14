import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 80.0
INITIAL_THICKNESS = 8.0
WALL_THICKNESS = 2.0
CORNER_FILLET_RADIUS = 3.0
BOSS_WIDTH = 30.0
BOSS_HEIGHT = 30.0
BOSS_DEPTH = 6.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
HOLE_ROWS = 3
HOLE_COLS = 3

panel = s3d.box("panel", PANEL_WIDTH, PANEL_HEIGHT, INITIAL_THICKNESS)
s3d.fillet(panel, CORNER_FILLET_RADIUS, edges="top")
cavity_width = PANEL_WIDTH - 2 * WALL_THICKNESS
cavity_height = PANEL_HEIGHT - 2 * WALL_THICKNESS
cavity_depth = INITIAL_THICKNESS - WALL_THICKNESS
cavity = s3d.at(s3d.box("underside cavity cutter", cavity_width, cavity_height, cavity_depth + WALL_THICKNESS), z=-WALL_THICKNESS)
s3d.cut(panel, cavity)
boss_cutter_depth = BOSS_DEPTH + WALL_THICKNESS
boss = s3d.at(s3d.box("boss recess cutter", BOSS_WIDTH, BOSS_HEIGHT, boss_cutter_depth), z=INITIAL_THICKNESS - boss_cutter_depth / 2)
s3d.cut(panel, boss)
s3d.hole(panel, HOLE_DIAMETER, depth=INITIAL_THICKNESS, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING).move(z=INITIAL_THICKNESS))