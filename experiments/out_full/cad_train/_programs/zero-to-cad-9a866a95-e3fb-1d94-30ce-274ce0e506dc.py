import sand3d as s3d

SHAFT_TOTAL_LENGTH = 80.0
SHAFT_DIAMETER = 20.0
SHOULDER_LENGTH = 20.0
SHOULDER_DIAMETER = 30.0
KEYWAY_WIDTH = 6.0
KEYWAY_DEPTH = 4.0
CHAMFER_SIZE = 1.0
BEARING_HOLE_DIAMETER = 10.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 12.0

shaft_section_length = SHAFT_TOTAL_LENGTH - SHOULDER_LENGTH
shaft = s3d.revolve("Shaft", [(0, 0), (SHAFT_DIAMETER / 2 - CHAMFER_SIZE, 0), (SHAFT_DIAMETER / 2, CHAMFER_SIZE), (SHAFT_DIAMETER / 2, shaft_section_length), (SHOULDER_DIAMETER / 2, shaft_section_length), (SHOULDER_DIAMETER / 2, SHAFT_TOTAL_LENGTH - CHAMFER_SIZE), (SHOULDER_DIAMETER / 2 - CHAMFER_SIZE, SHAFT_TOTAL_LENGTH), (0, SHAFT_TOTAL_LENGTH)])

keyway = s3d.at(s3d.box("Keyway", KEYWAY_DEPTH, KEYWAY_WIDTH, SHAFT_TOTAL_LENGTH * 1.2), x=SHAFT_DIAMETER / 2 - KEYWAY_DEPTH / 2, z=0)
s3d.cut(shaft, keyway)

hole_depth = SHOULDER_DIAMETER * 1.5
hole_start_z = SHAFT_TOTAL_LENGTH - SHOULDER_LENGTH / 2
bearing = s3d.at(s3d.cylinder("Bearing cutter", BEARING_HOLE_DIAMETER, hole_depth), z=hole_start_z)
s3d.cut(shaft, bearing)
mounts = s3d.at(s3d.cylinder("Mount cutter", MOUNT_HOLE_DIAMETER, hole_depth), on=s3d.grid(2, 2, MOUNT_HOLE_SPACING, MOUNT_HOLE_SPACING), z=hole_start_z)
s3d.cut(shaft, mounts)