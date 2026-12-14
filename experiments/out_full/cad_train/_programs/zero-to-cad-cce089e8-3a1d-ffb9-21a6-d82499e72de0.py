import sand3d as s3d

CHANNEL_WIDTH = 80.0
CHANNEL_HEIGHT = 50.0
CHANNEL_DEPTH = 30.0
WALL_THICKNESS = 2.0
RIB_WIDTH = 30.0
RIB_HEIGHT = 12.0
HOLE_DIAMETER = 4.0
CHAMFER_SIZE = 0.5

inner_width = CHANNEL_WIDTH - 2 * WALL_THICKNESS
cavity_height = CHANNEL_HEIGHT - WALL_THICKNESS
cavity_center_y = WALL_THICKNESS
rib_center_y = -CHANNEL_HEIGHT / 2 - RIB_HEIGHT / 2

channel = s3d.box("channel", CHANNEL_WIDTH, CHANNEL_HEIGHT, CHANNEL_DEPTH)
s3d.chamfer(channel, CHAMFER_SIZE, edges="side")
cavity = s3d.at(s3d.box("cavity", inner_width, cavity_height, CHANNEL_DEPTH + 2 * WALL_THICKNESS), y=cavity_center_y, z=-WALL_THICKNESS)
s3d.cut(channel, cavity)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, WALL_THICKNESS), y=rib_center_y, z=CHANNEL_DEPTH / 2 - WALL_THICKNESS / 2)
s3d.join(channel, rib)
s3d.hole(channel, HOLE_DIAMETER, on=s3d.grid(3, 1, inner_width / 3).move(y=-CHANNEL_HEIGHT / 2), depth=CHANNEL_HEIGHT + 4 * WALL_THICKNESS)
s3d.at(channel, z=CHANNEL_DEPTH / 2)