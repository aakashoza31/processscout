import sand3d as s3d

BEARING_SEAT_RADIUS = 8.0
BEARING_OUTER_RADIUS = 10.0
SHELL_OUTER_RADIUS = 28.0
TOTAL_HEIGHT = 60.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 4.0
CHAMFER_SIZE = 1.0

hollow = s3d.cone("hollow", BEARING_OUTER_RADIUS * 2, TOTAL_HEIGHT, d2=SHELL_OUTER_RADIUS * 2)
hollow = s3d.hole(hollow, BEARING_SEAT_RADIUS * 2)
rib_length = SHELL_OUTER_RADIUS - BEARING_OUTER_RADIUS
rib = s3d.box("rib", RIB_WIDTH, rib_length, RIB_THICKNESS)
rib = s3d.at(rib, y=-rib_length / 2, z=TOTAL_HEIGHT / 4)
rib2 = s3d.at(s3d.copy(rib), z=TOTAL_HEIGHT / 2)
rib3 = s3d.at(s3d.copy(rib), z=3 * TOTAL_HEIGHT / 4)
hollow = s3d.join(hollow, rib, rib2, rib3)
s3d.chamfer(hollow, CHAMFER_SIZE, edges="top")