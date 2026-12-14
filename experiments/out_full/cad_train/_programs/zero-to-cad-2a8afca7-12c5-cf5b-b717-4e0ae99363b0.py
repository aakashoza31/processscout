import sand3d as s3d

PANEL_WIDTH = 100
PANEL_HEIGHT = 80
PANEL_THICKNESS = 5
HOLE_DIAMETER = 5
HOLE_SPACING = 15
HOLE_COUNT = 6
EDGE_FILLET = 1
CONNECTOR_DIA = 8
CONNECTOR_SPACING = 20
CONNECTOR_ROWS = 2
CONNECTOR_COLS = 3
RIB_WIDTH = 4
RIB_HEIGHT = 2
RIB_SPACING = 20
BOSS_DIA = 12
BOSS_HEIGHT = 3

panel = s3d.box("panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
s3d.at(panel, z=2.5)
s3d.chamfer(panel, EDGE_FILLET, angle=45)
panel = s3d.hole(panel, HOLE_DIAMETER + 2, on=[(0, -45), (0, -30), (0, -15), (0, 0), (0, 15), (0, 30)])
s3d.hole(panel, CONNECTOR_DIA + 2, on=s3d.grid(CONNECTOR_COLS, CONNECTOR_ROWS, CONNECTOR_SPACING, CONNECTOR_SPACING).move(y=10))

def rib(y):
    part = s3d.box("rib", PANEL_WIDTH - 20, RIB_WIDTH, RIB_HEIGHT)
    s3d.at(part, y=y, z=1)
    s3d.chamfer(part, EDGE_FILLET, angle=45)
    return part

s3d.join(panel, [rib(-20), rib(0), rib(20)])
boss = s3d.cylinder("boss", BOSS_DIA, BOSS_HEIGHT)
s3d.at(boss, z=PANEL_THICKNESS + BOSS_HEIGHT / 2 + 2)
s3d.join(panel, boss)