import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 12.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 18.0
MOUNT_HOLE_DIA = 6.0
CSK_DIA = 10.0
CSK_ANGLE = 82.0
MOUNT_OFFSET = 15.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 10.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 0.5
plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS)
plate = s3d.at(plate, z=RIB_THICKNESS)
rib_long = s3d.box("long_bottom_rib", PLATE_LENGTH, RIB_WIDTH, RIB_THICKNESS)
rib_cross = s3d.box("cross_bottom_rib", RIB_WIDTH, PLATE_WIDTH, RIB_THICKNESS)
plate = s3d.join(plate, rib_long, rib_cross)
boss_straight = s3d.at(s3d.cylinder("boss_lower", BOSS_DIAMETER, BOSS_HEIGHT - CHAMFER_SIZE), z=RIB_THICKNESS + PLATE_THICKNESS)
boss_bevel = s3d.at(s3d.cone("boss_chamfer", BOSS_DIAMETER, CHAMFER_SIZE, d2=BOSS_DIAMETER - 2 * CHAMFER_SIZE), z=RIB_THICKNESS + PLATE_THICKNESS + BOSS_HEIGHT - 2 * CHAMFER_SIZE)
plate = s3d.join(plate, boss_straight, boss_bevel)
hole_x = PLATE_LENGTH / 2 - MOUNT_OFFSET
hole_y = PLATE_WIDTH / 2 - MOUNT_OFFSET
hole_frames = s3d.grid(2, 2, 2 * hole_x, 2 * hole_y).move(z=RIB_THICKNESS + PLATE_THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIA, on=hole_frames, csk=(CSK_DIA, CSK_ANGLE))