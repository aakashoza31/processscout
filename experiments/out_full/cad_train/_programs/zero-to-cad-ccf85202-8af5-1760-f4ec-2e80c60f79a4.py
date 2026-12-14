import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 2.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 10.0
HOLE_DIAMETER = 4.0
HOLE_RADIUS = 25.0
HOLE_COUNT = 4
CHAMFER = 0.5

panel = s3d.box("WallMountPanel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PANEL_THICKNESS)
s3d.join(panel, boss)
s3d.hole(panel, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_RADIUS))
s3d.chamfer(panel, CHAMFER, angle=1)