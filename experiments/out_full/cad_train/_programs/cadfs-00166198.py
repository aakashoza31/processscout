import sand3d as s3d

PLATE_WIDTH = 30.0
PLATE_HEIGHT = 33.1
PLATE_DEPTH = 5.0
OUTER_DIAMETER = 30.0
INNER_DIAMETER = 25.4
BOSS_DEPTH = 12.0
CUT_DEPTH = 25.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH)
boss = s3d.at(s3d.cylinder("OuterBoss", OUTER_DIAMETER, BOSS_DEPTH), z=PLATE_DEPTH)
s3d.join(plate, boss)
s3d.hole(plate, INNER_DIAMETER, depth=CUT_DEPTH, on=(0, 0))