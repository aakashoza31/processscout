import sand3d as s3d

SPACER_WIDTH = 70.0
SPACER_DEPTH = 30.0
BASE_THICKNESS = 5.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 12.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 4.0
RIB_OFFSET = 25.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.8

base = s3d.box("Base", SPACER_WIDTH, SPACER_DEPTH, BASE_THICKNESS)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
rib_total_height = BASE_THICKNESS + RIB_HEIGHT
rib = s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, rib_total_height)
rib_left = s3d.at(s3d.copy(rib), x=-RIB_OFFSET)
rib_right = s3d.at(rib, x=RIB_OFFSET)
s3d.join(base, boss)
s3d.join(base, rib_left)
s3d.join(base, rib_right)
s3d.fillet(base, FILLET_RADIUS, edges="side")
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")