import sand3d as s3d

CHANNEL_WIDTH = 70.0
CHANNEL_HEIGHT = 40.0
CHANNEL_DEPTH = 20.0
WALL_THICKNESS = 1.5
RIB_THICKNESS = 1.0
RIB_COUNT = 4
HOLE_DIAMETER = 4.0
COUNTERSINK_DIAMETER = 7.0
COUNTERSINK_ANGLE = 82.0
HOLE_COUNT = 5
CHAMFER_SIZE = 0.5
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 6.0
SLOT_DEPTH = WALL_THICKNESS + 0.3

interior_width = CHANNEL_WIDTH - 2 * WALL_THICKNESS
rib_height = CHANNEL_HEIGHT - 2 * WALL_THICKNESS
rib_length = CHANNEL_DEPTH - 2 * WALL_THICKNESS
rib_pitch = interior_width / RIB_COUNT
hole_pitch = interior_width / (HOLE_COUNT + 1)

channel = s3d.box("Channel", CHANNEL_WIDTH, CHANNEL_DEPTH, CHANNEL_HEIGHT)
cavity = s3d.at(s3d.box("Cavity", interior_width, CHANNEL_DEPTH - 2 * WALL_THICKNESS, rib_height), z=WALL_THICKNESS)
s3d.cut(channel, cavity)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, rib_length, rib_height), y=WALL_THICKNESS, z=WALL_THICKNESS)
ribs = s3d.at(ribs, on=s3d.grid(RIB_COUNT, 1, rib_pitch))
s3d.join(channel, ribs)

front = s3d.Frame((0, CHANNEL_DEPTH / 2, CHANNEL_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1))
holes = s3d.grid(HOLE_COUNT, 1, hole_pitch, on=front)
s3d.hole(channel, HOLE_DIAMETER, on=holes, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))

slot = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, SLOT_DEPTH + WALL_THICKNESS, SLOT_HEIGHT), y=-CHANNEL_DEPTH / 2 + (SLOT_DEPTH + WALL_THICKNESS) / 2, z=CHANNEL_HEIGHT / 2)
s3d.cut(channel, slot)
s3d.chamfer(channel, CHAMFER_SIZE, edges="all")