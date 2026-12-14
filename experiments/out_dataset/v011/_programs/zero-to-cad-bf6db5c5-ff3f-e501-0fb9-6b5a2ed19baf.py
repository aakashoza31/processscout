import sand3d as s3d

TOTAL_LENGTH = 80.0
BASE_OUTER_RADIUS = 15.0
MID_OUTER_RADIUS = 12.0
FRONT_OUTER_RADIUS = 18.0
WALL_THICKNESS = 3.0
VISOR_WIDTH = 30.0
VISOR_HEIGHT = 8.0
VISOR_THICKNESS = 4.0
PORT_RADIUS = 5.0
PORT_LENGTH = 12.0
MOUNT_HOLE_RADIUS = 2.0
MOUNT_SPACING = 50.0
CHAMFER_SIZE = 1.0

shell = s3d.loft("shell",
    s3d.at(s3d.circle(2 * BASE_OUTER_RADIUS), z=0),
    s3d.at(s3d.circle(2 * MID_OUTER_RADIUS), z=TOTAL_LENGTH / 2),
    s3d.at(s3d.circle(2 * FRONT_OUTER_RADIUS), z=TOTAL_LENGTH), follow=True)
inner = s3d.loft("inner",
    s3d.at(s3d.circle(2 * (BASE_OUTER_RADIUS - WALL_THICKNESS)), z=0),
    s3d.at(s3d.circle(2 * (MID_OUTER_RADIUS - WALL_THICKNESS)), z=TOTAL_LENGTH / 2),
    s3d.at(s3d.circle(2 * (FRONT_OUTER_RADIUS - WALL_THICKNESS)), z=TOTAL_LENGTH), follow=True)
shell = s3d.cut(shell, inner)
# Close the annular ends while leaving the interior cavity between them.
bottom = s3d.tube("bottom", 2 * BASE_OUTER_RADIUS, 2 * (BASE_OUTER_RADIUS - WALL_THICKNESS), WALL_THICKNESS)
top = s3d.at(s3d.tube("top", 2 * FRONT_OUTER_RADIUS, 2 * (FRONT_OUTER_RADIUS - WALL_THICKNESS), WALL_THICKNESS), z=TOTAL_LENGTH - WALL_THICKNESS)
shell = s3d.join(shell, bottom, top)
visor = s3d.at(s3d.box("visor", VISOR_WIDTH, VISOR_HEIGHT, VISOR_THICKNESS), z=TOTAL_LENGTH)
shell = s3d.join(shell, visor)
s3d.hole(shell, 2 * PORT_RADIUS, depth=PORT_LENGTH + WALL_THICKNESS + CHAMFER_SIZE)
