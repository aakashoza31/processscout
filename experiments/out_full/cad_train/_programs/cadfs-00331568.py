import sand3d as s3d

PLATE_WIDTH = 120.0
PLATE_DEPTH = 120.0
PLATE_THICKNESS = 19.5
POCKET_DIAMETER = 80.0
POCKET_DEPTH = 10.0
BOSS_WIDTH = 20.0
BOSS_DEPTH = 20.0
BOSS_HEIGHT = 9.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
s3d.pocket(plate, s3d.circle(POCKET_DIAMETER), depth=POCKET_DEPTH, on=plate.face("top"))
boss = s3d.at(s3d.box("CentralBoss", BOSS_WIDTH, BOSS_DEPTH, BOSS_HEIGHT), x=0, y=0, z=PLATE_THICKNESS - POCKET_DEPTH)
s3d.join(plate, boss)