import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
SOCKET_RADIUS = 12.0
SOCKET_HEIGHT = 20.0
BLIND_HOLE_DIAMETER = 5.0
BLIND_HOLE_DEPTH = 15.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_OFFSET = 10.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 30.0
RIB_THICKNESS = 4.0
RIB_SPACING = 30.0
CHAMFER_SIZE = 1.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 6.0
SLOT_OFFSET = 5.0

plate = s3d.extrude("base plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_OFFSET, PLATE_WIDTH - 2 * MOUNT_OFFSET).move(y=0))
s3d.pocket(plate, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=PLATE_THICKNESS, on=plate.face("top").move(y=PLATE_WIDTH / 2 - SLOT_OFFSET - SLOT_WIDTH / 2))
ribs = s3d.at(s3d.extrude("bottom rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT, chamfer=CHAMFER_SIZE), RIB_THICKNESS), on=s3d.grid(2, 1, RIB_SPACING).move(z=-RIB_THICKNESS))
s3d.join(plate, ribs)
socket = s3d.at(s3d.cylinder("socket", 2 * SOCKET_RADIUS, SOCKET_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, socket)
s3d.hole(plate, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=plate.face("top"))