import sand3d as s3d
PLATE_LEN = 80.0
PLATE_WID = 60.0
PLATE_THK = 8.0
OUTER_STEP_RADIUS = 15.0
INNER_STEP_RADIUS = 10.0
OUTER_STEP_DEPTH = 3.0
INNER_STEP_DEPTH = 6.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 8.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_SPACING = 12.0
VENT_HOLE_DIA = 3.0
VENT_HOLE_RADIUS = 25.0
VENT_HOLE_COUNT = 6
CHAMFER_DIST = 1.0

plate = s3d.box("Plate", PLATE_LEN, PLATE_WID, PLATE_THK)
s3d.chamfer(plate, CHAMFER_DIST)
s3d.hole(plate, 2 * INNER_STEP_RADIUS, depth=INNER_STEP_DEPTH, cbore=(2 * OUTER_STEP_RADIUS, OUTER_STEP_DEPTH))
s3d.hole(plate, VENT_HOLE_DIA, on=s3d.ring(VENT_HOLE_COUNT, VENT_HOLE_RADIUS))
mount_x = PLATE_LEN / 2 - MOUNT_HOLE_OFFSET - MOUNT_HOLE_DIA / 2
mount_y = PLATE_WID / 2 - MOUNT_HOLE_OFFSET - MOUNT_HOLE_DIA / 2
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * mount_x, 2 * mount_y))
channels = s3d.extrude("rib channels", s3d.rect(RIB_WIDTH, PLATE_WID - 2 * MOUNT_HOLE_OFFSET), RIB_HEIGHT)
channels = s3d.at(channels, x=-2, z=0, on=s3d.grid(5, 1, RIB_SPACING))
s3d.cut(plate, channels)