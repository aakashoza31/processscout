import sand3d as s3d

PLATE_WIDTH = 80
PLATE_LENGTH = 80
PLATE_THICKNESS = 8
OUTER_CHAMFER = 1
MOUNT_HOLE_DIAMETER = 5
MOUNT_HOLE_OFFSET = 10
POCKET_WIDTH = 50
POCKET_LENGTH = 50
POCKET_DEPTH = 6
POCKET_FILLET = 2
BOSS_DIAMETER = 20
BOSS_HEIGHT = 12
RIB_WIDTH = 10
RIB_HEIGHT = 6
RIB_OFFSET = 15

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_LENGTH, chamfer=OUTER_CHAMFER), PLATE_THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=(MOUNT_HOLE_OFFSET, MOUNT_HOLE_OFFSET))
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_LENGTH, r=POCKET_FILLET), depth=POCKET_DEPTH)
# Shift the entire source construction upward so the underside ribs begin at z=0.
plate = s3d.at(plate, z=RIB_HEIGHT)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=RIB_HEIGHT)
rib_long = s3d.at(s3d.box("Long rib", RIB_WIDTH, PLATE_LENGTH - 2 * RIB_OFFSET, RIB_HEIGHT), z=0)
rib_cross = s3d.at(s3d.box("Cross rib", PLATE_WIDTH - 2 * RIB_OFFSET, RIB_WIDTH, RIB_HEIGHT), z=0)
s3d.join(plate, boss, rib_long, rib_cross)