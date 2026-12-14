import sand3d as s3d

SOCKET_WIDTH = 80.0
SOCKET_DEPTH = 50.0
BODY_HEIGHT = 15.0
WALL_THICKNESS = 5.0
LIP_HEIGHT = 8.0
LIP_EXTENSION = 20.0
THROUGH_HOLE_DIAMETER = 6.0
COUNTERBORE_DIAMETER = 12.0
COUNTERBORE_DEPTH = 4.0
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_SPACING = 30.0
CHAMFER_SIZE = 1.0

inner_width = SOCKET_WIDTH - 2 * WALL_THICKNESS
inner_depth = SOCKET_DEPTH - 2 * WALL_THICKNESS
lip_width = SOCKET_WIDTH - WALL_THICKNESS
lip_center_y = SOCKET_DEPTH / 2 - LIP_EXTENSION / 2
mount_hole_depth = WALL_THICKNESS + WALL_THICKNESS / 2
mount_hole_x = SOCKET_WIDTH / 2 - mount_hole_depth / 2

body = s3d.box("Socket body", SOCKET_WIDTH, SOCKET_DEPTH, BODY_HEIGHT)
s3d.pocket(body, s3d.rect(inner_width, inner_depth), depth=BODY_HEIGHT)
lip = s3d.at(s3d.box("Lip", lip_width, LIP_EXTENSION, LIP_HEIGHT), y=lip_center_y, z=BODY_HEIGHT)
s3d.join(body, lip)

side_frames = [
    s3d.Frame((mount_hole_x, -MOUNT_HOLE_SPACING / 2, BODY_HEIGHT / 2), normal=(1, 0, 0)),
    s3d.Frame((mount_hole_x, MOUNT_HOLE_SPACING / 2, BODY_HEIGHT / 2), normal=(1, 0, 0)),
    s3d.Frame((-mount_hole_x, -MOUNT_HOLE_SPACING / 2, BODY_HEIGHT / 2), normal=(-1, 0, 0)),
    s3d.Frame((-mount_hole_x, MOUNT_HOLE_SPACING / 2, BODY_HEIGHT / 2), normal=(-1, 0, 0)),
]
s3d.hole(body, MOUNT_HOLE_DIAMETER, depth=mount_hole_depth, on=side_frames)
s3d.hole(body, THROUGH_HOLE_DIAMETER, depth=SOCKET_DEPTH + WALL_THICKNESS, on=s3d.Frame((0, -SOCKET_DEPTH / 2, BODY_HEIGHT / 2), normal=(0, -1, 0)))
s3d.hole(body, THROUGH_HOLE_DIAMETER, depth=COUNTERBORE_DEPTH, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH), on=s3d.Frame((0, -SOCKET_DEPTH / 2, BODY_HEIGHT / 2), normal=(0, -1, 0)))
s3d.chamfer(body, CHAMFER_SIZE, edges="side")