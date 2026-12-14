import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_HEIGHT = 30.0
CHANNEL_DEPTH = 20.0
WALL_THICKNESS = 1.0
FILLET_RADIUS = 0.5
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
HOLE_COUNT = 5
SLOT_WIDTH = 8.0
SLOT_HEIGHT = 10.0
SLOT_OFFSET = 20.0

channel = s3d.box("channel", CHANNEL_LENGTH, CHANNEL_DEPTH, CHANNEL_HEIGHT)
inner = s3d.box("hollow", CHANNEL_LENGTH - 2 * WALL_THICKNESS, CHANNEL_DEPTH - 2 * WALL_THICKNESS, CHANNEL_HEIGHT - 2 * WALL_THICKNESS)
inner = s3d.at(inner, z=WALL_THICKNESS)
s3d.cut(channel, inner)
slot = s3d.box("slot", SLOT_WIDTH, CHANNEL_DEPTH + 2, SLOT_HEIGHT)
slot = s3d.at(slot, x=SLOT_OFFSET - CHANNEL_LENGTH / 2, z=(CHANNEL_HEIGHT - SLOT_HEIGHT) / 2)
s3d.cut(channel, slot)
s3d.chamfer(channel, CHAMFER_DISTANCE)
s3d.soften(channel, FILLET_RADIUS)
front = s3d.Frame(origin=(-CHANNEL_LENGTH / 2, -CHANNEL_DEPTH / 2, CHANNEL_HEIGHT / 2), normal=(0, -1, 0), up=(1, 0, 0))
holes = s3d.grid(HOLE_COUNT, 1, HOLE_SPACING, on=front).move(x=-CHANNEL_LENGTH / 2)
s3d.hole(channel, HOLE_DIAMETER, on=holes)