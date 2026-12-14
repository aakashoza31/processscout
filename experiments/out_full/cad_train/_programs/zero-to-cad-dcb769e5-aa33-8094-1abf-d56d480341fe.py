import sand3d as s3d

OUTER_DIAMETER = 80
INNER_DIAMETER = 20
COLLAR_THICKNESS = 15
BOSS_HEIGHT = 8
BOSS_DIAMETER = 30
POCKET_WIDTH = 6
POCKET_DEPTH = 4
CHAMFER_DISTANCE = 1
SCREW_HOLE_DIAMETER = 3

collar = s3d.tube("collar", OUTER_DIAMETER, INNER_DIAMETER, COLLAR_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=COLLAR_THICKNESS)
rib_height = COLLAR_THICKNESS + BOSS_HEIGHT - 2
rib_diameter = (INNER_DIAMETER + BOSS_DIAMETER) / 2
rib = s3d.at(s3d.cylinder("rib", rib_diameter, rib_height), z=rib_height / 2)
s3d.join(collar, boss, rib)
pocket_height = COLLAR_THICKNESS + BOSS_HEIGHT - COLLAR_THICKNESS / 2
pocket = s3d.at(s3d.box("pocket", POCKET_WIDTH, POCKET_DEPTH, pocket_height), x=OUTER_DIAMETER / 2 - POCKET_DEPTH / 2)
s3d.cut(collar, pocket, s3d.transform(s3d.copy(pocket), mirror="x"))
s3d.chamfer(collar, CHAMFER_DISTANCE, angle=30)