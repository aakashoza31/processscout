import sand3d as s3d
OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
CAP_HEIGHT = 20.0
SENSOR_CAVITY_DIAMETER = 30.0
SENSOR_CAVITY_DEPTH = 12.0
CHAMFER_DISTANCE = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_PITCH = 50.0
GROOVE_HEIGHT = 2.0
GROOVE_DEPTH = 1.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 6.0
RIB_SPACING = 20.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
sensor_radius = SENSOR_CAVITY_DIAMETER / 2
groove_radius = inner_radius - GROOVE_DEPTH / 2
cap = s3d.revolve("cap", [(0, 0), (groove_radius - GROOVE_DEPTH / 2, 0), (groove_radius - GROOVE_DEPTH / 2, GROOVE_HEIGHT), (groove_radius + GROOVE_DEPTH / 2, GROOVE_HEIGHT), (groove_radius + GROOVE_DEPTH / 2, 0), (outer_radius, 0), (outer_radius, CAP_HEIGHT - CHAMFER_DISTANCE), (outer_radius - CHAMFER_DISTANCE, CAP_HEIGHT), (sensor_radius, CAP_HEIGHT), (sensor_radius, CAP_HEIGHT - SENSOR_CAVITY_DEPTH), (0, CAP_HEIGHT - SENSOR_CAVITY_DEPTH)])