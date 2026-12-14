import sand3d as s3d

PANEL_WIDTH = 80
PANEL_HEIGHT = 60
PANEL_THICKNESS = 2
BOSS_WIDTH = 20
BOSS_LENGTH = 30
BOSS_THICKNESS = 5
FILLET_RADIUS = 1
HOLE_DIAMETER = 7
HOLE_SPACING = 10
HOLE_COUNT = 8
RIB_WIDTH = 15
RIB_LENGTH = 40
RIB_DEPTH = 1

panel = s3d.at(s3d.box("panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS), x=-BOSS_THICKNESS / 2, z=BOSS_LENGTH / 2 - PANEL_THICKNESS / 2)
boss = s3d.at(s3d.box("boss", BOSS_THICKNESS, BOSS_WIDTH, BOSS_LENGTH), x=PANEL_WIDTH / 2)
hole_frames = s3d.grid(HOLE_COUNT, 1, HOLE_SPACING, on=boss.face("top")).move(x=-((HOLE_COUNT - 1) * HOLE_SPACING) / 2)
s3d.join(panel, boss)
s3d.fillet(panel, FILLET_RADIUS, edges="boss.side")
s3d.hole(panel, HOLE_DIAMETER, on=hole_frames)
s3d.pocket(panel, s3d.rect(RIB_WIDTH, RIB_LENGTH), depth=RIB_DEPTH, on=panel.face("bottom"))