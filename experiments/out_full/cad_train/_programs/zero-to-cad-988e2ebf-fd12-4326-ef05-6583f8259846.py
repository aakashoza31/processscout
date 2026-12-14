import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
CORNER_FILLET_RADIUS = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET_X = 15.0
MOUNT_HOLE_OFFSET_Y = 15.0
CENTRAL_BOSS_DIAMETER = 20.0
CENTRAL_BOSS_HEIGHT = 6.0
RIB_THICKNESS = 2.0
RIB_EXTRA_HEIGHT = 2.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_FILLET_RADIUS), PLATE_THICKNESS)
boss = s3d.cylinder("CentralBoss", CENTRAL_BOSS_DIAMETER, CENTRAL_BOSS_HEIGHT)
s3d.join(plate, boss)
rib_height = PLATE_THICKNESS + RIB_EXTRA_HEIGHT
rib_length_y = PLATE_LENGTH - 2 * CORNER_FILLET_RADIUS
rib_length_x = PLATE_WIDTH - 2 * CORNER_FILLET_RADIUS
rib_y = s3d.at(s3d.box("RibY", rib_length_y, RIB_THICKNESS, rib_height), y=PLATE_WIDTH / 2 + RIB_THICKNESS / 2)
rib_y_other = s3d.at(s3d.box("RibYOther", rib_length_y, RIB_THICKNESS, rib_height), y=-PLATE_WIDTH / 2 - RIB_THICKNESS / 2)
rib_x = s3d.at(s3d.box("RibX", RIB_THICKNESS, rib_length_x, rib_height), x=PLATE_LENGTH / 2 + RIB_THICKNESS / 2)
rib_x_other = s3d.at(s3d.box("RibXOther", RIB_THICKNESS, rib_length_x, rib_height), x=-PLATE_LENGTH / 2 - RIB_THICKNESS / 2)
s3d.join(plate, rib_y, rib_y_other, rib_x, rib_x_other)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET_X, 2 * MOUNT_HOLE_OFFSET_Y))