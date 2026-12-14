import sand3d as s3d

OUTER_WIDTH = 70.0
OUTER_HEIGHT = 50.0
WALL_THICKNESS = 2.0
CHANNEL_DEPTH = 30.0
RIB_HEIGHT_FACTOR = 0.6
RIB_THICKNESS = 3.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_Y = 12.0
CHAMFER_SIZE = 0.8

inner_width = OUTER_WIDTH - WALL_THICKNESS
inner_height = OUTER_HEIGHT - 2 * WALL_THICKNESS
rib_height = inner_height * RIB_HEIGHT_FACTOR

channel = s3d.box("Channel", OUTER_WIDTH, OUTER_HEIGHT, CHANNEL_DEPTH)
cavity = s3d.at(s3d.box("Cavity", inner_width, inner_height, CHANNEL_DEPTH + WALL_THICKNESS), x=WALL_THICKNESS / 2)
s3d.cut(channel, cavity)
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, rib_height, CHANNEL_DEPTH), x=-OUTER_WIDTH / 2 + WALL_THICKNESS + RIB_THICKNESS / 2)
s3d.join(channel, rib)
s3d.hole(channel, HOLE_DIAMETER, on=[s3d.local(channel, x=0, y=0, z=CHANNEL_DEPTH / 2 - HOLE_OFFSET_Y, ry=90), s3d.local(channel, x=0, y=0, z=CHANNEL_DEPTH / 2 + HOLE_OFFSET_Y, ry=90)])
s3d.chamfer(channel, CHAMFER_SIZE, angle=30)