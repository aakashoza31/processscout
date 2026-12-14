import sand3d as s3d

CHANNEL_WIDTH = 50
CHANNEL_HEIGHT = 30
WALL_THICKNESS = 5
EXTRUDE_DEPTH = 80
CHAMFER_DISTANCE = 2
HOLE_DIAMETER = 5
HOLE_SPACING = 20
HOLE_OFFSET = 15
RIB_THICKNESS = 3

channel = s3d.box("channel", CHANNEL_WIDTH, CHANNEL_HEIGHT, EXTRUDE_DEPTH)
inner = s3d.at(s3d.box("inner_cut", CHANNEL_WIDTH - WALL_THICKNESS, CHANNEL_HEIGHT - 2 * WALL_THICKNESS, EXTRUDE_DEPTH + WALL_THICKNESS), x=WALL_THICKNESS / 2, z=-WALL_THICKNESS / 2)
channel = s3d.cut(channel, inner)
bridge_width = CHANNEL_WIDTH / 2 - WALL_THICKNESS - RIB_THICKNESS / 2
bridge = s3d.at(s3d.box("rib_bridge", bridge_width, RIB_THICKNESS, EXTRUDE_DEPTH), x=(-CHANNEL_WIDTH / 2 + WALL_THICKNESS + (WALL_THICKNESS + RIB_THICKNESS / 2)) / 2)
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, CHANNEL_HEIGHT - 2 * WALL_THICKNESS, EXTRUDE_DEPTH), x=WALL_THICKNESS + RIB_THICKNESS / 2)
s3d.join(channel, bridge, rib)
s3d.chamfer(channel, CHAMFER_DISTANCE, edges="all", angle=30)
hole_frames = s3d.grid(1, 4, 0, HOLE_SPACING).turn(ry=90).move(x=-CHANNEL_WIDTH / 2 + WALL_THICKNESS / 2, z=HOLE_OFFSET)
s3d.hole(channel, HOLE_DIAMETER, on=hole_frames)
