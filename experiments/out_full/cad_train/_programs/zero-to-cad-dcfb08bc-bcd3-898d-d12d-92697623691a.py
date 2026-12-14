import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_LENGTH = 80.0
PLATE_THICKNESS = 10.0
EDGE_CHAMFER = 2.0
POCKET_CLEARANCE = 6.0
POCKET_DEPTH = 4.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 6.0
BOSS_HOLE_DIAMETER = 6.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 12.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 5.0

plate = s3d.at(s3d.box("Plate", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS), z=10.0)
s3d.chamfer(plate, EDGE_CHAMFER)
s3d.pocket(plate, s3d.rect(PLATE_WIDTH - 2 * POCKET_CLEARANCE, PLATE_LENGTH - 2 * POCKET_CLEARANCE), depth=POCKET_DEPTH, on=plate.face("top"))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=10.0)
s3d.join(plate, boss)
s3d.hole(plate, BOSS_HOLE_DIAMETER, depth=PLATE_THICKNESS + BOSS_HEIGHT, on=(0, 0))
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET))
long_rib = s3d.at(s3d.box("Long rib", RIB_WIDTH, PLATE_LENGTH - 2 * RIB_WIDTH, RIB_HEIGHT), z=5.0)
s3d.join(plate, long_rib)
cross_rib = s3d.at(s3d.box("Cross rib", PLATE_WIDTH - 2 * RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), z=0.0)
s3d.join(plate, cross_rib)