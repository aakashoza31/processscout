import sand3d as s3d

SHELL_WIDTH = 80.0
SHELL_DEPTH = 60.0
SHELL_HEIGHT = 30.0
SHELL_THICKNESS = 3.0
SHELL_CORNER_RADIUS = 5.0
SHELL_CHAMFER = 1.0
SOCKET_WIDTH = 30.0
SOCKET_DEPTH = 20.0
SOCKET_HEIGHT = 15.0
CAVITY_DEPTH = 8.0
SOCKET_FILLET_RADIUS = 2.0
NOTCH_WIDTH = 6.0
NOTCH_HEIGHT = 4.0
HOLE_DIAMETER = 3.0
EDGE_OFFSET = 5.0

shell = s3d.box("shell", SHELL_WIDTH, SHELL_DEPTH, SHELL_HEIGHT)
s3d.chamfer(shell, SHELL_CHAMFER, angle=45)
front_y = -SHELL_DEPTH / 2 + SHELL_THICKNESS
socket_profile = s3d.poly([
    (-SOCKET_WIDTH / 2, -SOCKET_DEPTH / 2),
    (SOCKET_WIDTH / 2, -SOCKET_DEPTH / 2),
    (SOCKET_WIDTH / 2, -NOTCH_HEIGHT / 2),
    (SOCKET_WIDTH / 2 - NOTCH_WIDTH, 0),
    (SOCKET_WIDTH / 2, NOTCH_HEIGHT / 2),
    (SOCKET_WIDTH / 2, SOCKET_DEPTH / 2),
    (-SOCKET_WIDTH / 2 + NOTCH_WIDTH, SOCKET_DEPTH / 2),
    (-SOCKET_WIDTH / 2, 0),
    (-SOCKET_WIDTH / 2 + NOTCH_WIDTH, -NOTCH_HEIGHT / 2),
    (-SOCKET_WIDTH / 2, -SOCKET_DEPTH / 2),
])
socket_profile = s3d.transform(socket_profile, y=front_y)
socket_tool = s3d.extrude("socket opening", socket_profile, SHELL_HEIGHT + 2 * SHELL_THICKNESS)
s3d.cut(shell, socket_tool)
cavity = s3d.box("cavity", SOCKET_WIDTH - 2 * SHELL_THICKNESS, SOCKET_DEPTH - 2 * SHELL_THICKNESS, CAVITY_DEPTH)
cavity = s3d.at(cavity, y=front_y)
s3d.cut(shell, cavity)
s3d.hole(shell, HOLE_DIAMETER, on=s3d.grid(2, 1, SHELL_WIDTH - 2 * EDGE_OFFSET), depth=SHELL_HEIGHT + SHELL_THICKNESS)
