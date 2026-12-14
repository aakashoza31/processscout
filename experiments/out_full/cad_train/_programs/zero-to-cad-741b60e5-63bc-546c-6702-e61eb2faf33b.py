import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
PLATE_CHAMFER = 1.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 3.0
BOSS_LENGTH = 20.0
BOSS_WIDTH = 30.0
BOSS_HEIGHT = 12.0
BOSS_FILLET = 2.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = BOSS_HEIGHT - 2.0
HOLE_SPACING = 20.0
MOUNT_HOLE_DIA = 8.0
MOUNT_HOLE_OFFSET = 5.0

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(plate, PLATE_CHAMFER, edges="bottom")
ribs = s3d.at(s3d.box("rib", PLATE_LENGTH, RIB_WIDTH, RIB_HEIGHT), y=PLATE_WIDTH / 2 - RIB_WIDTH / 2)
rib_other = s3d.at(s3d.copy(ribs), y=-(PLATE_WIDTH / 2 - RIB_WIDTH / 2))
s3d.join(plate, ribs, rib_other)
boss = s3d.extrude("boss", s3d.rect(BOSS_LENGTH, BOSS_WIDTH, r=BOSS_FILLET), BOSS_HEIGHT)
boss = s3d.at(boss, z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[(-HOLE_SPACING, 0, PLATE_THICKNESS + BOSS_HEIGHT), (0, 0, PLATE_THICKNESS + BOSS_HEIGHT), (HOLE_SPACING, 0, PLATE_THICKNESS + BOSS_HEIGHT)])
mount_x = PLATE_LENGTH / 2 - MOUNT_HOLE_OFFSET
mount_y = PLATE_WIDTH / 2 - MOUNT_HOLE_OFFSET
s3d.hole(plate, MOUNT_HOLE_DIA, on=[(mount_x, mount_y, PLATE_THICKNESS), (-mount_x, mount_y, PLATE_THICKNESS), (mount_x, -mount_y, PLATE_THICKNESS), (-mount_x, -mount_y, PLATE_THICKNESS)])