import sand3d as s3d

OUTER_DIA = 80.0
PLATE_THK = 5.0
INNER_HOLE_DIA = 20.0
COUNTERBORE_DIA = 35.0
COUNTERBORE_DEPTH = 2.5
FILLET_RAD = 1.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 10.0
BOSS_DIA = 15.0
BOSS_HEIGHT = 2.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 30.0
RIB_WIDTH = 4.0
RIB_LENGTH = 20.0
RIB_HEIGHT = 0.8

plate = s3d.cylinder("Washer", OUTER_DIA, PLATE_THK)
s3d.fillet(plate, FILLET_RAD, edges="top bottom")
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.ring(4, OUTER_DIA / 2 - MOUNT_HOLE_OFFSET))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIA, BOSS_HEIGHT), x=OUTER_DIA / 4, z=PLATE_THK)
rib = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), x=INNER_HOLE_DIA / 2 + (OUTER_DIA / 2 - INNER_HOLE_DIA / 2) / 2, z=PLATE_THK)
s3d.join(plate, boss, rib)
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=PLATE_THK / 2)