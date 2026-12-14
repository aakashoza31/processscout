import sand3d as s3d

HANDLE_LENGTH = 80.0
HANDLE_WIDTH = 30.0
HANDLE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
GRIP_RADIUS = 6.0
GRIP_OFFSET_Y = 0.0
PAD_WIDTH = 20.0
PAD_HEIGHT = 12.0
PAD_DEPTH = 4.0
MOUNT_HOLE_DIA = 3.0
MOUNT_HOLE_SPACING = 12.0
CHAMFER_DIST = 0.5

body = s3d.box("Handle", HANDLE_WIDTH, HANDLE_HEIGHT, HANDLE_LENGTH)
s3d.hole(body, GRIP_RADIUS * 2)
cavity = s3d.box("Shell cavity", HANDLE_WIDTH - 2 * WALL_THICKNESS, HANDLE_HEIGHT - 2 * WALL_THICKNESS, HANDLE_LENGTH - 2 * WALL_THICKNESS)
cavity_hole = s3d.cylinder("Cavity grip exclusion", 2 * (GRIP_RADIUS + WALL_THICKNESS), HANDLE_LENGTH - 2 * WALL_THICKNESS + WALL_THICKNESS)
s3d.cut(cavity, cavity_hole)
s3d.cut(body, s3d.at(cavity, z=WALL_THICKNESS))
pad_tool = s3d.at(s3d.box("Pad recess", PAD_WIDTH, PAD_DEPTH + WALL_THICKNESS, PAD_HEIGHT), y=HANDLE_HEIGHT / 2 - PAD_DEPTH / 2 - WALL_THICKNESS / 2, z=HANDLE_LENGTH / 2 - PAD_HEIGHT / 2)
s3d.cut(body, pad_tool)
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).turn(rx=90).move(y=HANDLE_HEIGHT / 2, z=HANDLE_LENGTH / 2))
s3d.chamfer(body, CHAMFER_DIST, edges="side", angle=30)