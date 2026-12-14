import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 12.0
OUTER_CHAMFER = 1.0
CENTRAL_CYL_DIA = 30.0
CENTRAL_CYL_DEPTH = 6.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
SLOT_OFFSET = 18.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 20.0
CBORE_RADIUS = 2.0
CBORE_OUTER = 4.0
CBORE_DEPTH = 3.0
RIB_WIDTH = 6.0
RIB_LENGTH = 20.0
RIB_HEIGHT = 4.0
RIB_OFFSET = 15.0
plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS, taper=4.76)
s3d.pocket(plate, s3d.circle(CENTRAL_CYL_DIA), depth=CENTRAL_CYL_DEPTH, on=plate.face("top"))
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=PLATE_THICKNESS, on=s3d.Frame((0, SLOT_OFFSET, PLATE_THICKNESS)))
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=PLATE_THICKNESS, on=s3d.Frame((0, -SLOT_OFFSET, PLATE_THICKNESS)))
mount_x = (PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET) / 2
mount_y = (PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET) / 2
mounts = s3d.grid(2, 2, 2 * mount_x, 2 * mount_y)
s3d.hole(plate, MOUNT_HOLE_DIA, on=mounts, cbore=(CBORE_OUTER, CBORE_DEPTH))
rib_profile = s3d.rect(RIB_WIDTH, RIB_LENGTH)
ribs = s3d.at(s3d.extrude("Underside rib", rib_profile, RIB_HEIGHT), on=s3d.grid(2, 2, 2 * RIB_OFFSET, 2 * RIB_OFFSET), z=-RIB_HEIGHT)
s3d.join(plate, ribs)