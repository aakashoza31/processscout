import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
RIB_HEIGHT = 10.0
RIB_WIDTH = 5.0
RIB_SPACING = 15.0
CENTRAL_HOLE_DIAMETER = 8.0
CENTRAL_HOLE_DEPTH = PLATE_THICKNESS + RIB_HEIGHT - 2.0
EDGE_CHAMFER = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=EDGE_CHAMFER), PLATE_THICKNESS)
rib_frames = s3d.grid(4, 3, RIB_SPACING, RIB_SPACING).move(x=-RIB_SPACING / 6)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), on=rib_frames)
s3d.join(plate, ribs)
mount_x = PLATE_LENGTH / 2 - MOUNT_HOLE_OFFSET
mount_y = PLATE_WIDTH / 2 - MOUNT_HOLE_OFFSET
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=[(mount_x, mount_y), (-mount_x, mount_y), (-mount_x, -mount_y), (mount_x, -mount_y)])
s3d.hole(plate, CENTRAL_HOLE_DIAMETER, on=(0, 0), depth=CENTRAL_HOLE_DEPTH)