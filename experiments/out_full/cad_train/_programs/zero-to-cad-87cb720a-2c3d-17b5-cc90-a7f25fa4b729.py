import sand3d as s3d

CLAMP_LENGTH = 80.0
CLAMP_WIDTH = 40.0
CLAMP_THICKNESS = 8.0
CORNER_RADIUS = 5.0
EDGE_MARGIN = 8.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_SPACING = 10.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 4.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 25.0
CHAMFER_DIST = 1.0

outline = s3d.poly([(-CLAMP_LENGTH / 2, -CLAMP_WIDTH / 2), (CLAMP_LENGTH / 2, -CLAMP_WIDTH / 2), (CLAMP_LENGTH / 2, CLAMP_WIDTH / 2 - CORNER_RADIUS), s3d.arc(center=(0, -55), r=80, start=60.26, end=119.74)])
base = s3d.extrude("Base", outline, CLAMP_THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, edges="all")
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), on=s3d.grid(7, 1, RIB_SPACING), z=CLAMP_THICKNESS)
s3d.join(base, ribs)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=CLAMP_THICKNESS)
s3d.join(base, boss)
side_holes = s3d.Frame((CLAMP_LENGTH / 2, 0, CLAMP_THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(1, 3, 0, HOLE_SPACING, on=side_holes))