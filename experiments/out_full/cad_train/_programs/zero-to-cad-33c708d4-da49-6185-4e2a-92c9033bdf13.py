import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 30.0
INLET_WIDTH = 20.0
INLET_HEIGHT = 15.0
INLET_CHAMFER = 2.0
CHANNEL_RADIUS = 5.0
OUTLET_DIAMETER = 12.0
OUTLET_OFFSET_Y = 15.0
OUTLET_OFFSET_Z = 10.0

part = s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.chamfer(part, INLET_CHAMFER)
inlet = s3d.at(s3d.box("Inlet cutter", BLOCK_LENGTH + 4 * INLET_CHAMFER, INLET_WIDTH, INLET_HEIGHT), z=(BLOCK_HEIGHT - INLET_HEIGHT) / 2)
s3d.cut(part, inlet)
channel_path = s3d.spline([(0, 0, BLOCK_HEIGHT / 2), (-BLOCK_LENGTH / 3, 0, 3 * BLOCK_HEIGHT / 4), (-2 * BLOCK_LENGTH / 3, 0, BLOCK_HEIGHT)])
s3d.cut(part, s3d.wire("Channel cutter", channel_path, 2 * CHANNEL_RADIUS))
s3d.hole(part, OUTLET_DIAMETER, on=s3d.Frame((-BLOCK_LENGTH / 3, -BLOCK_WIDTH / 2, 3 * BLOCK_HEIGHT / 4), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.hole(part, OUTLET_DIAMETER, on=s3d.Frame((-BLOCK_LENGTH / 3, -BLOCK_WIDTH / 2 + OUTLET_OFFSET_Y, BLOCK_HEIGHT), normal=(0, 0, 1)))