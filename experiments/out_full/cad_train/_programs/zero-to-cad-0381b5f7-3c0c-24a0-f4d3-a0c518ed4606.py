import sand3d as s3d

PANEL_LENGTH = 80.0
PANEL_WIDTH = 60.0
PANEL_THICKNESS = 5.0
CABLE_HOLE_RADIUS = 4.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 12.0
GRID_ROWS = 4
GRID_COLS = 5
CHAMFER_DISTANCE = 1.0
BOSS_RADIUS = 5.0
BOSS_HEIGHT = 10.0
BOSS_OFFSET_X = -30.0
BOSS_OFFSET_Y = 0.0

panel = s3d.box("Panel", PANEL_LENGTH, PANEL_WIDTH, PANEL_THICKNESS)
s3d.hole(panel, 2 * CABLE_HOLE_RADIUS)
dodecagon_tool = s3d.extrude("Dodecagon cutter", s3d.polygon(12, HOLE_DIAMETER), PANEL_THICKNESS + 2 * CHAMFER_DISTANCE)
frames = s3d.grid(GRID_COLS, GRID_ROWS, HOLE_SPACING, HOLE_SPACING).move(x=-2 * HOLE_SPACING, y=-1.5 * HOLE_SPACING)
s3d.cut(panel, s3d.at(dodecagon_tool, on=frames, z=-CHAMFER_DISTANCE))
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), x=BOSS_OFFSET_X, y=BOSS_OFFSET_Y)
s3d.join(panel, boss)
s3d.chamfer(panel, CHAMFER_DISTANCE, edges="bottom")