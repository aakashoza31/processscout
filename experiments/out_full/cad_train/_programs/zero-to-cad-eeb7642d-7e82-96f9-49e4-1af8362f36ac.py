import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 5.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 10.0
THROUGH_HOLE_DIAMETER = 20.0
RIB_OFFSET = 5.0
RIB_HEIGHT = 4.0
RIB_FILLET = 1.0
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_MARGIN = 10.0

plate = s3d.extrude("Result", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
rib_width = BOSS_DIAMETER + 2 * RIB_OFFSET
rib = s3d.at(s3d.box("rib", rib_width, rib_width, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.fillet(rib, RIB_FILLET, edges="top")
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, rib, boss)
s3d.hole(plate, THROUGH_HOLE_DIAMETER, depth=PLATE_THICKNESS + BOSS_HEIGHT + RIB_HEIGHT)
mount_x = PLATE_WIDTH / 2 - MOUNT_MARGIN
mount_y = PLATE_HEIGHT / 2 - MOUNT_MARGIN
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=[(mount_x, mount_y), (-mount_x, mount_y), (-mount_x, -mount_y), (mount_x, -mount_y)], depth=PLATE_THICKNESS + BOSS_HEIGHT + RIB_HEIGHT)