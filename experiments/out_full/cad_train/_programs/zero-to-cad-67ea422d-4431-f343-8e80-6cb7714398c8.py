import sand3d as s3d

PLATE_WIDTH = 100
PLATE_THICKNESS = 80
PLATE_HEIGHT = 8
PLATE_EDGE_CHAMFER = 2
TAB_LENGTH = 20
TAB_THICKNESS = 30
RIB_WIDTH = 10
RIB_DEPTH = 70
RIB_HEIGHT = 4
BOSS_DIAMETER = 30
BOSS_HEIGHT = 6

plate = s3d.extrude("MountSocket", s3d.poly([(-52.5, -22.5), (67.5, -22.5), (67.5, 7.5), (47.5, 7.5), (47.5, 57.5), (-52.5, 57.5)]), PLATE_HEIGHT)
plate = s3d.chamfer(plate, PLATE_EDGE_CHAMFER, edges="side", angle=30)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), x=-52.5, y=-22.5, z=PLATE_HEIGHT)
boss = s3d.at(s3d.cylinder("Central boss", BOSS_DIAMETER, BOSS_HEIGHT), x=-52.5, y=-22.5, z=PLATE_HEIGHT)
s3d.join(plate, rib, boss)