import sand3d as s3d

WIDTH = 80.0
DEPTH = 60.0
HEIGHT = 20.0
WALL_THICKNESS = 4.0
SOCKET_DIAMETER = 30.0
CSK_DIAMETER = 6.0
CSK_HEAD_DIAMETER = 12.0
CSK_ANGLE = 90.0
CHAMFER_LEN = 1.0
FILLET_RADIUS = 3.0
MOUNT_HOLE_DIAM = 5.0
MOUNT_SPACING_X = 40.0
MOUNT_SPACING_Y = 30.0

part = s3d.box("Part", WIDTH, DEPTH, HEIGHT)
s3d.chamfer(part, CHAMFER_LEN)
inner_depth = HEIGHT - 2 * WALL_THICKNESS - FILLET_RADIUS
cutter_extra = CHAMFER_LEN + WALL_THICKNESS
cavity = s3d.at(s3d.cylinder("Socket cavity", SOCKET_DIAMETER, inner_depth + cutter_extra), x=WIDTH/2, y=DEPTH/2)
s3d.cut(part, cavity)
s3d.hole(part, MOUNT_HOLE_DIAM, on=s3d.grid(2, 2, MOUNT_SPACING_X, MOUNT_SPACING_Y))
s3d.hole(part, CSK_DIAMETER, csk=(CSK_HEAD_DIAMETER, CSK_ANGLE), on=s3d.Frame((-WIDTH/2, 0, HEIGHT/2), normal=(-1, 0, 0)))