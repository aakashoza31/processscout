import sand3d as s3d

CHANNEL_WIDTH = 60.0
CHANNEL_HEIGHT = 30.0
CHANNEL_LENGTH = 80.0
WALL_THICKNESS = 4.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 15.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 10.0

INNER_WIDTH = CHANNEL_WIDTH - 2 * WALL_THICKNESS
INNER_HEIGHT = CHANNEL_HEIGHT - WALL_THICKNESS

channel = s3d.box("Channel", CHANNEL_WIDTH, CHANNEL_HEIGHT, CHANNEL_LENGTH)
s3d.chamfer(channel, CHAMFER_SIZE, edges="all", angle=30)
inner = s3d.box("Inner channel cutter", INNER_WIDTH, INNER_HEIGHT, CHANNEL_LENGTH + 2 * CHAMFER_SIZE)
s3d.at(inner, y=-WALL_THICKNESS / 2, z=-CHAMFER_SIZE)
s3d.cut(channel, inner)
rib_center_x = -(INNER_WIDTH / 2) + RIB_THICKNESS / 2
rib_center_y = -CHANNEL_HEIGHT / 2 + WALL_THICKNESS + RIB_HEIGHT / 2
rib = s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, CHANNEL_LENGTH)
s3d.at(rib, x=rib_center_x, y=rib_center_y)
s3d.join(channel, rib)