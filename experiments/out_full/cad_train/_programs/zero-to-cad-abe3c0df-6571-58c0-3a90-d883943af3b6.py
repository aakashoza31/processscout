import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
BOSS_LENGTH = 40.0
BOSS_WIDTH = 30.0
BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 8.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 10.0
RIB_EXTENSION = 10.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(BOSS_LENGTH, BOSS_WIDTH), depth=PLATE_THICKNESS, on=plate.face("bottom"))
boss = s3d.extrude("Boss", s3d.rect(BOSS_LENGTH, BOSS_WIDTH, r=FILLET_RADIUS), BOSS_HEIGHT)
boss = s3d.at(boss, z=PLATE_THICKNESS)
rib_length = BOSS_WIDTH + 2 * RIB_EXTENSION
rib_x = s3d.box("Rib", RIB_WIDTH, rib_length, RIB_HEIGHT)
rib_y = s3d.box("Rib", BOSS_LENGTH + 2 * RIB_EXTENSION, RIB_WIDTH, RIB_HEIGHT)
ribs_x = s3d.at(rib_x, x=BOSS_LENGTH / 2 + RIB_WIDTH / 2, z=PLATE_THICKNESS)
ribs_x = s3d.join(ribs_x, s3d.transform(s3d.copy(ribs_x), mirror="x"))
ribs_y = s3d.at(rib_y, y=BOSS_WIDTH / 2 + RIB_WIDTH / 2, z=PLATE_THICKNESS)
ribs_y = s3d.join(ribs_y, s3d.transform(s3d.copy(ribs_y), mirror="y"))
s3d.join(plate, boss, ribs_x, ribs_y)
s3d.hole(plate, HOLE_DIAMETER, depth=PLATE_THICKNESS + BOSS_HEIGHT, on=(0, 0))