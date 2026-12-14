import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 80.0
PANEL_THICKNESS = 2.0
HOLE_DIAMETER = 5.5
HOLE_SPACING = 20.0
GRID_ORIGIN = -HOLE_SPACING
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 0.8
POCKET_WIDTH = 30.0
POCKET_DEPTH = 1.5
BOSS_HOLE_DIAMETER = 4.0
EDGE_HOLE_DIAMETER = 3.0
EDGE_HOLE_COUNT = 4
EDGE_HOLE_SPACING = 18.0
CHAMFER_SIZE = 0.5

panel = s3d.box("finished panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(3, 3, HOLE_SPACING, HOLE_SPACING).move(x=GRID_ORIGIN, y=GRID_ORIGIN))
s3d.hole(panel, EDGE_HOLE_DIAMETER, on=s3d.grid(1, EDGE_HOLE_COUNT, 0, EDGE_HOLE_SPACING).move(x=PANEL_WIDTH / 2 - 5.0, y=-((EDGE_HOLE_COUNT - 1) / 2) * EDGE_HOLE_SPACING))
s3d.pocket(panel, s3d.rect(POCKET_WIDTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=panel.face("top"))
boss = s3d.at(s3d.cylinder("mounting boss", BOSS_DIAMETER, BOSS_HEIGHT), z=0)
s3d.join(panel, boss)
s3d.hole(panel, BOSS_HOLE_DIAMETER, depth=BOSS_HEIGHT, on=panel.face("bottom"))
s3d.chamfer(panel, CHAMFER_SIZE, edges="top bottom", angle=30)
