import sand3d as s3d

PLATE_SIDE = 80.0
PLATE_THICKNESS = 5.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 30.0
BOSS_DIAMETER = 6.0
BOSS_HEIGHT = 10.0
RIB_HEIGHT = 8.0
RIB_WIDTH = 5.0
RIB_SPACING = 20.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 30.0
FILLET_RADIUS = 1.5

plate = s3d.box("Result", PLATE_SIDE, PLATE_SIDE, PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=PLATE_THICKNESS + 0.1, on=plate.face("side").move(x=PLATE_SIDE / 2 - SLOT_WIDTH / 2))
boss = s3d.cylinder("CentralBoss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.fillet(boss, FILLET_RADIUS, edges="all")
boss = s3d.at(boss, z=0)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y))