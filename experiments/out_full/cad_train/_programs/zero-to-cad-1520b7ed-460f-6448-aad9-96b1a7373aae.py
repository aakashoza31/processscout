import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_WIDTH = 40.0
CHANNEL_HEIGHT = 30.0
WALL_THICKNESS = 3.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_LENGTH = 0.6 * CHANNEL_LENGTH
HOLE_RADIUS = 5.0
HOLE_DEPTH = 12.0
CHAMFER_LEN = 1.0

body = s3d.box("channel bottom", CHANNEL_LENGTH, CHANNEL_WIDTH, WALL_THICKNESS)
wall = s3d.box("side wall", CHANNEL_LENGTH, WALL_THICKNESS, CHANNEL_HEIGHT - WALL_THICKNESS)
wall_a = s3d.at(s3d.copy(wall), y=-(CHANNEL_WIDTH - WALL_THICKNESS) / 2, z=WALL_THICKNESS)
wall_b = s3d.at(wall, y=(CHANNEL_WIDTH - WALL_THICKNESS) / 2, z=WALL_THICKNESS)
s3d.join(body, wall_a, wall_b)
rib = s3d.box("bottom rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT)
rib = s3d.at(rib, y=0, z=-RIB_HEIGHT)
s3d.join(body, rib)
hole_frame = s3d.Frame((0, CHANNEL_WIDTH / 2, CHANNEL_HEIGHT * 0.6), normal=(0, 1, 0))
s3d.hole(body, 2 * HOLE_RADIUS, on=hole_frame, depth=HOLE_DEPTH + WALL_THICKNESS)
s3d.chamfer(body, CHAMFER_LEN, edges="side")