import sand3d as s3d
KNOB_RADIUS = 30.0
KNOB_HEIGHT = 20.0
LEDGE_RADIUS = 25.0
LEDGE_DEPTH = 5.0
WALL_THICKNESS = 3.0
SOCKET_RADIUS = 8.0
SOCKET_DEPTH = KNOB_HEIGHT - LEDGE_DEPTH - 2.0
CHAMFER_DIST = 0.5
MOUNT_HOLE_RADIUS = 2.0
MOUNT_HOLE_SPACING = 40.0
body = s3d.cylinder("Knob", 2 * KNOB_RADIUS, KNOB_HEIGHT)
cavity = s3d.at(s3d.cylinder("Inner cavity", 2 * (KNOB_RADIUS - WALL_THICKNESS), KNOB_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
ledge = s3d.at(s3d.cylinder("Ledge opening", 2 * LEDGE_RADIUS, LEDGE_DEPTH + WALL_THICKNESS), z=KNOB_HEIGHT - LEDGE_DEPTH + WALL_THICKNESS / 2)
s3d.cut(body, ledge)
side_tool = s3d.at(s3d.cylinder("Mounting hole tool", 2 * MOUNT_HOLE_RADIUS, KNOB_HEIGHT + 2 * WALL_THICKNESS), y=MOUNT_HOLE_SPACING / 2, z=KNOB_HEIGHT / 2, ry=90)
s3d.cut(body, side_tool, s3d.transform(s3d.copy(side_tool), mirror="y"))