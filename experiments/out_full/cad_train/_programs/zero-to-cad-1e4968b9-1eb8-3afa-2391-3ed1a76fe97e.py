import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 80.0
BASE_THICKNESS = 8.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 20.0
MOUNT_HOLE_DIA = 4.0
HOLE_OFFSET = 6.0
BASE_CHAMFER = 1.0
SHOULDER_WIDTH = 50.0
SHOULDER_DEPTH = 50.0
SHOULDER_HEIGHT = 5.0
SHOULDER_CHAMFER = 0.8
SOCKET_DIAMETER = 30.0

plate = s3d.box("XMountSocketHoldDown", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
slot = s3d.at(s3d.box("side_slot", SLOT_WIDTH, SLOT_HEIGHT, BASE_THICKNESS + 0.1), x=BASE_WIDTH / 2, y=BASE_DEPTH / 2, z=-0.05)
s3d.cut(plate, slot)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, BASE_WIDTH - 2 * HOLE_OFFSET, BASE_DEPTH - 2 * HOLE_OFFSET))
s3d.chamfer(plate, BASE_CHAMFER, angle=30)
shoulder = s3d.at(s3d.box("shoulder", SHOULDER_WIDTH, SHOULDER_DEPTH, SHOULDER_HEIGHT), z=BASE_THICKNESS)
s3d.join(plate, shoulder)
s3d.hole(plate, SOCKET_DIAMETER, on=(0, 0), depth=BASE_THICKNESS + SHOULDER_HEIGHT + 0.1)
s3d.chamfer(plate, SHOULDER_CHAMFER, angle=30, edges="top")