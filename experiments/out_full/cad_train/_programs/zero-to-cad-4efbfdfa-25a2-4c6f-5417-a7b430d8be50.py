import sand3d as s3d

PANEL_WIDTH = 100.0
PANEL_HEIGHT = 80.0
PANEL_THICKNESS = 5.0
HOLE_DIA = 6.0
HOLE_DEPTH = 8.0
HOLE_SPACING_Y = 20.0
NUM_ROWS = 6
COL_OFFSET = PANEL_WIDTH / 4.0
STAGGER = HOLE_SPACING_Y / 2.0
BOSS_DIA = 30.0
BOSS_HEIGHT = 8.0
BOSS_WALL = 4.0
BOSS_RECESS = 4.0
RIB_HEIGHT = 3.0
CHAMFER = 0.5

panel = s3d.box("Panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
s3d.hole(panel, HOLE_DIA, depth=HOLE_DEPTH, on=s3d.grid(1, NUM_ROWS, 0, HOLE_SPACING_Y).move(x=-COL_OFFSET, y=-PANEL_HEIGHT / 2 + HOLE_SPACING_Y / 2))
s3d.hole(panel, HOLE_DIA, depth=HOLE_DEPTH, on=s3d.grid(1, NUM_ROWS, 0, HOLE_SPACING_Y).move(x=COL_OFFSET, y=-PANEL_HEIGHT / 2 + HOLE_SPACING_Y))
s3d.hole(panel, HOLE_DIA, depth=HOLE_DEPTH, on=(COL_OFFSET, PANEL_HEIGHT / 2 - HOLE_SPACING_Y / 2))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIA, BOSS_HEIGHT), z=PANEL_THICKNESS)
boss = s3d.hole(boss, BOSS_DIA - 2 * BOSS_WALL, depth=BOSS_RECESS, on=(0, 0))
s3d.chamfer(boss, CHAMFER, edges="top", angle=30)
rib_profile = s3d.poly([(-30, -20), (30, -20), s3d.arc(center=(30, -15), r=5, start=-90, end=90), (30, 20), s3d.arc(center=(0, -5), r=39.05, start=38.66, end=141.34)])
rib = s3d.at(s3d.extrude("Rib", rib_profile, RIB_HEIGHT), z=PANEL_THICKNESS)
s3d.join(panel, boss, rib)