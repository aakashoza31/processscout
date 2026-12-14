import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_THICKNESS = 8.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 15.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 6.0
RIB_SPACING = 30.0
HINGE_KNUCKLE_RADIUS = 12.0
HINGE_KNUCKLE_HEIGHT = 20.0
PIN_DIAMETER = 6.0
CHAMFER_DISTANCE = 2.0

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
rib_length = BASE_WIDTH - 2 * MOUNT_HOLE_OFFSET
ribs = s3d.at(s3d.box("Ribs", RIB_WIDTH, rib_length, RIB_HEIGHT), on=s3d.grid(2, 1, BASE_LENGTH - 2 * RIB_SPACING), z=BASE_THICKNESS)
s3d.join(base, ribs)
knuckle_x = -BASE_LENGTH / 2 + HINGE_KNUCKLE_RADIUS
knuckle = s3d.revolve("Knuckle", [(0, 0), (HINGE_KNUCKLE_RADIUS, 0), (HINGE_KNUCKLE_RADIUS, HINGE_KNUCKLE_HEIGHT - CHAMFER_DISTANCE), (HINGE_KNUCKLE_RADIUS - CHAMFER_DISTANCE, HINGE_KNUCKLE_HEIGHT), (0, HINGE_KNUCKLE_HEIGHT)])
s3d.at(knuckle, x=knuckle_x, z=BASE_THICKNESS)
s3d.join(base, knuckle)
mount_x = BASE_LENGTH / 2 - MOUNT_HOLE_OFFSET
mount_y = BASE_WIDTH / 2 - MOUNT_HOLE_OFFSET
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=[(-mount_x, -mount_y), (mount_x, -mount_y), (-mount_x, mount_y), (mount_x, mount_y)])
s3d.hole(base, PIN_DIAMETER, on=(knuckle_x, 0))