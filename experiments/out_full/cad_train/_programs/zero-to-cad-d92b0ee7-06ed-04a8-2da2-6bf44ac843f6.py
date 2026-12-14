import sand3d as s3d

CAP_DIAMETER = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
FLANGE_EXTRA = 5.0
FLANGE_HEIGHT = 4.0
KEYWAY_WIDTH = 12.0
KEYWAY_DEPTH = 8.0
KEYWAY_HEIGHT = 20.0
THREAD_DIAMETER = 20.0
INSERT_LENGTH = 25.0
TOP_CHAMFER = 2.0
COUNTERSINK_DIAMETER = 12.0
COUNTERSINK_DEPTH = 3.0
COUNTERSINK_ANGLE = 90.0

outer_radius = CAP_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
shell_floor_z = FLANGE_HEIGHT + WALL_THICKNESS
shell_roof_z = CAP_HEIGHT - WALL_THICKNESS
body_height = CAP_HEIGHT - TOP_CHAMFER

body = s3d.cylinder("Cap", CAP_DIAMETER, body_height)
crown = s3d.at(s3d.cone("Top chamfer", CAP_DIAMETER, TOP_CHAMFER, d2=CAP_DIAMETER - 2 * TOP_CHAMFER), z=body_height)
s3d.join(body, crown)
flange = s3d.at(s3d.cylinder("Flange", CAP_DIAMETER + 2 * FLANGE_EXTRA, FLANGE_HEIGHT), z=-FLANGE_HEIGHT)
s3d.join(body, flange)

cavity_height = shell_roof_z - shell_floor_z
cavity = s3d.at(s3d.cylinder("Shell cavity", 2 * inner_radius, cavity_height), z=shell_floor_z)
s3d.cut(body, cavity)

keyway = s3d.at(s3d.box("Keyway cutter", KEYWAY_DEPTH, KEYWAY_WIDTH, KEYWAY_HEIGHT), x=outer_radius - KEYWAY_DEPTH / 2, y=-KEYWAY_WIDTH / 2, z=-KEYWAY_HEIGHT / 2)
s3d.cut(body, keyway)

bore_bottom = CAP_HEIGHT - INSERT_LENGTH
bore = s3d.at(s3d.cylinder("Insert bore", THREAD_DIAMETER, INSERT_LENGTH + 0.01), z=bore_bottom)
s3d.cut(body, bore)