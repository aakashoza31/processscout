import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_HEIGHT = 30.0
CHANNEL_WIDTH = 15.0
WALL_THICKNESS = 1.0
RELIEF_LENGTH = 20.0
RELIEF_DEPTH = 5.0
RELIEF_HEIGHT = 10.0
HOLE_DIAMETER = 5.5
HOLE_SPACING = 25.0
HOLE_OFFSET_FROM_BOTTOM = 10.0
CHAMFER_SIZE = 0.5

channel = s3d.box("Channel", CHANNEL_LENGTH, CHANNEL_HEIGHT, CHANNEL_WIDTH)
s3d.at(channel, x=0, y=0, z=2)
s3d.chamfer(channel, CHAMFER_SIZE, edges="top bottom")
interior = s3d.box("Interior", CHANNEL_LENGTH - 2 * WALL_THICKNESS, CHANNEL_HEIGHT - 2 * WALL_THICKNESS, CHANNEL_WIDTH - 2 * WALL_THICKNESS)
s3d.at(interior, x=0, y=0, z=3)
s3d.cut(channel, interior)
relief = s3d.box("Relief cutter", RELIEF_DEPTH + 2 * WALL_THICKNESS, RELIEF_LENGTH, RELIEF_HEIGHT)
s3d.at(relief, x=CHANNEL_LENGTH / 2 - RELIEF_DEPTH + WALL_THICKNESS, y=0, z=CHANNEL_WIDTH + 2 - RELIEF_HEIGHT / 2)
s3d.cut(channel, relief)
rib = s3d.box("Bottom rib", CHANNEL_LENGTH * 0.8, WALL_THICKNESS * 2, WALL_THICKNESS * 2)
s3d.at(rib, x=0, y=0, z=0)
s3d.join(channel, rib)
y0 = -CHANNEL_HEIGHT / 2 + HOLE_OFFSET_FROM_BOTTOM + HOLE_DIAMETER / 2
hole_frames = [s3d.Frame((0, y0 + i * HOLE_SPACING, CHANNEL_WIDTH / 2 + 2), normal=(1, 0, 0)) for i in range(3)]
s3d.hole(channel, HOLE_DIAMETER, on=hole_frames)
