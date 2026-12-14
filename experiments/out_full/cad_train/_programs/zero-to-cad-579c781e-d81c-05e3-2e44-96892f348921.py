import sand3d as s3d
import math

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 3.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 5.0
BOSS_DEPTH = 6.0
HOLE_DIAMETER = 3.0
COUNTERSINK_DIAMETER = 6.0
COUNTERSINK_ANGLE = 82.0
HOLE_SPACING = 15.0
HOLE_COUNT = 5
HOLE_OFFSET_Y = -10.0
CORNER_HOLE_DIA = 4.0
CORNER_HOLE_OFFSET = 5.0
CHAMFER_SIZE = 0.5

panel = s3d.extrude("Panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT), PANEL_THICKNESS)
boss_profile = s3d.poly([(-BOSS_RADIUS, 0), (BOSS_RADIUS, 0), s3d.arc(center=(0, BOSS_HEIGHT), r=BOSS_RADIUS, start=0, end=180)])
boss = s3d.extrude("Boss", boss_profile, BOSS_DEPTH, on=panel.face("top"))
s3d.join(panel, boss)
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(y=HOLE_OFFSET_Y), csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
s3d.hole(panel, CORNER_HOLE_DIA, on=s3d.grid(2, 2, PANEL_WIDTH - 2 * CORNER_HOLE_OFFSET, PANEL_HEIGHT - 2 * CORNER_HOLE_OFFSET))
s3d.chamfer(panel, CHAMFER_SIZE, edges="all")