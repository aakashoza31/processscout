import sand3d as s3d

PLATE_DIAMETER = 80.0
PLATE_THICKNESS = 8.0
POCKET_DIAMETER = 40.0
POCKET_DEPTH = 4.0
LEG_WIDTH = 15.0
LEG_LENGTH = 30.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 6.0

plate = s3d.cylinder("plate", PLATE_DIAMETER, PLATE_THICKNESS)
s3d.pocket(plate, s3d.circle(POCKET_DIAMETER), depth=POCKET_DEPTH, on=plate.face("bottom"))
legs = s3d.at(s3d.box("leg", LEG_WIDTH, LEG_LENGTH, PLATE_THICKNESS), on=s3d.grid(2, 1, PLATE_DIAMETER - LEG_WIDTH))
s3d.join(plate, legs)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS - 0.01)
s3d.join(plate, boss)