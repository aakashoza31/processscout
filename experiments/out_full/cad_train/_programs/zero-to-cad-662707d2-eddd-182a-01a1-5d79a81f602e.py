import sand3d as s3d
CHANNEL_WIDTH = 60.0
CHANNEL_HEIGHT = 30.0
CHANNEL_THICKNESS = 5.0
CHANNEL_LENGTH = 80.0
GUSSET_WIDTH = 35.0
GUSSET_HEIGHT = 25.0
PILOT_HOLE_DIAMETER = 6.0
PILOT_HOLE_OFFSET_X = 12.0
PILOT_HOLE_OFFSET_Y = 6.0
CHAMFER_DISTANCE = 2.0

channel = s3d.box("Channel", CHANNEL_WIDTH, CHANNEL_HEIGHT, CHANNEL_LENGTH)
channel = s3d.at(channel, x=-GUSSET_WIDTH / 2, z=0)
opening = s3d.box("Channel opening", CHANNEL_WIDTH - 2 * CHANNEL_THICKNESS, CHANNEL_HEIGHT - 2 * CHANNEL_THICKNESS, CHANNEL_LENGTH + 0.02)
opening = s3d.at(opening, x=-GUSSET_WIDTH / 2, z=-0.01)
s3d.cut(channel, opening)
gusset = s3d.extrude("Gusset", s3d.poly([(0, 0), (GUSSET_WIDTH, 0), (0, GUSSET_HEIGHT)]), CHANNEL_LENGTH)
gusset = s3d.at(gusset, x=CHANNEL_WIDTH / 2 - GUSSET_WIDTH / 2, y=-CHANNEL_HEIGHT / 2, z=CHANNEL_LENGTH / 2)
s3d.join(channel, gusset)
s3d.hole(channel, PILOT_HOLE_DIAMETER, depth=CHANNEL_LENGTH / 2 + 0.01, on=(-CHANNEL_WIDTH / 2 + PILOT_HOLE_OFFSET_X - GUSSET_WIDTH / 2, -CHANNEL_HEIGHT / 2 + PILOT_HOLE_OFFSET_Y))
s3d.chamfer(channel, CHAMFER_DISTANCE, edges="side")