import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 4.0
BOSS_WIDTH = 30.0
BOSS_DEPTH = 20.0
TAB_WIDTH = 10.0
TAB_HEIGHT = 5.0
BOSS_HEIGHT = 12.0
BOSS_HOLE_DIA = 4.0
BOSS_CHAMFER = 0.8
HOLE_DIA = 3.0
HOLE_SPACING_X = 12.0
HOLE_SPACING_Y = 12.0
HOLES_PER_ROW = 5
HOLES_PER_COL = 3
HOLE_DEPTH = 2.5

panel_top = PANEL_THICKNESS / 2
boss_top = panel_top + BOSS_HEIGHT
boss = s3d.extrude("boss", s3d.poly([
    (-BOSS_WIDTH / 2, -BOSS_DEPTH / 2),
    (BOSS_WIDTH / 2, -BOSS_DEPTH / 2),
    (BOSS_WIDTH / 2, BOSS_DEPTH / 2 - TAB_HEIGHT),
    (BOSS_WIDTH / 2 + TAB_WIDTH, BOSS_DEPTH / 2 - TAB_HEIGHT),
    (BOSS_WIDTH / 2 + TAB_WIDTH, BOSS_DEPTH / 2),
    (-BOSS_WIDTH / 2, BOSS_DEPTH / 2),
], chamfer=BOSS_CHAMFER), BOSS_HEIGHT)
panel = s3d.box("panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
s3d.at(boss, z=panel_top)
s3d.join(panel, boss)
s3d.hole(panel, BOSS_HOLE_DIA, on=(0, 0, boss_top), depth=BOSS_HEIGHT / 2)
s3d.hole(panel, HOLE_DIA, on=s3d.grid(HOLES_PER_ROW, HOLES_PER_COL, HOLE_SPACING_X, HOLE_SPACING_Y).move(z=boss_top), depth=HOLE_DEPTH)
