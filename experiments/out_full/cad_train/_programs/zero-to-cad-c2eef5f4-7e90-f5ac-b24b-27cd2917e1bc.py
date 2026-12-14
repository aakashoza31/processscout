import sand3d as s3d

PLATE_RADIUS = 45
PLATE_THICKNESS = 8
BOSS_RADIUS = 15
BOSS_HEIGHT = 12
RIB_WIDTH = 6
RIB_LENGTH = 12
RIB_HEIGHT = 3
RIB_COUNT = 3

plate = s3d.cylinder("Plate", PLATE_RADIUS * 2, PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, PLATE_RADIUS - RIB_WIDTH / 2), z=0)
s3d.join(plate, ribs)