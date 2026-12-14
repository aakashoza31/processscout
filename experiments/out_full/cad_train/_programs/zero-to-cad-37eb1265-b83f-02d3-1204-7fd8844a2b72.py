import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_HEIGHT = 20.0
CHANNEL_WIDTH = 30.0
WALL_THICKNESS = 1.0
CHAMFER_DISTANCE = 0.5
RIB_THICKNESS = 2.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 5.0
HOLE_DIAMETER = 3.0
HOLE_EDGE_CLEARANCE = WALL_THICKNESS + 2.0

body = s3d.box("channel", CHANNEL_LENGTH, CHANNEL_HEIGHT, CHANNEL_WIDTH)
s3d.chamfer(body, CHAMFER_DISTANCE)

cavity = s3d.box("shell cavity", CHANNEL_LENGTH - 2 * WALL_THICKNESS, CHANNEL_HEIGHT - 2 * WALL_THICKNESS, CHANNEL_WIDTH - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)

rib = s3d.box("top rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
rib = s3d.at(rib, y=CHANNEL_HEIGHT / 2 + RIB_THICKNESS / 2, z=CHANNEL_WIDTH / 2 - RIB_HEIGHT / 2)
s3d.join(body, rib)

hole_spacing_x = (CHANNEL_LENGTH - 2 * HOLE_EDGE_CLEARANCE) / 2
hole_spacing_z = (CHANNEL_WIDTH - 2 * HOLE_EDGE_CLEARANCE) / 2
hole_frames = s3d.grid(3, 3, hole_spacing_x, hole_spacing_z).turn(rx=90).move(y=CHANNEL_WIDTH / 2, z=-CHANNEL_HEIGHT / 2 + (WALL_THICKNESS + HOLE_DIAMETER) / 2)
s3d.hole(body, HOLE_DIAMETER, depth=WALL_THICKNESS + HOLE_DIAMETER, on=hole_frames)