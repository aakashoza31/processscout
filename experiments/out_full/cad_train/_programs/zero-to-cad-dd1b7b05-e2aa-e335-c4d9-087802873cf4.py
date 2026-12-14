import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_WIDTH = 40.0
CHANNEL_HEIGHT = 30.0
WALL_THICKNESS = 3.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 6.0
RIB_SPACING = 20.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 15.0
HOLE_DEPTH = 8.0
EDGE_MARGIN = WALL_THICKNESS + 2.0
CHAMFER_DIST = 0.5

channel = s3d.box("Channel", CHANNEL_LENGTH, CHANNEL_WIDTH, CHANNEL_HEIGHT)
cavity = s3d.at(s3d.box("Cavity", CHANNEL_LENGTH - 2 * WALL_THICKNESS, CHANNEL_WIDTH - 2 * WALL_THICKNESS, CHANNEL_HEIGHT - WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(channel, cavity)
s3d.chamfer(channel, CHAMFER_DIST)

ribs = s3d.at(s3d.box("Ribs", CHANNEL_LENGTH - 2 * WALL_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), y=RIB_SPACING / 2, z=WALL_THICKNESS)
rib2 = s3d.at(s3d.box("Rib", CHANNEL_LENGTH - 2 * WALL_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), y=-RIB_SPACING / 2, z=WALL_THICKNESS)
s3d.join(channel, ribs, rib2)

count_x = int((CHANNEL_LENGTH - 2 * EDGE_MARGIN) / HOLE_SPACING) + 1
count_z = int((CHANNEL_HEIGHT - WALL_THICKNESS - 2 * EDGE_MARGIN) / HOLE_SPACING) + 1
array_center_x = -CHANNEL_LENGTH / 2 + EDGE_MARGIN
array_center_z = WALL_THICKNESS + EDGE_MARGIN
hole_x_center = array_center_x + (count_x - 1) * HOLE_SPACING / 2
hole_z_center = array_center_z + (count_z - 1) * HOLE_SPACING / 2
frames = s3d.grid(count_x, count_z, HOLE_SPACING, HOLE_SPACING).move(x=hole_x_center, y=CHANNEL_WIDTH / 2, z=hole_z_center).turn(rx=90)
cutter = s3d.cylinder("Hole cutter", HOLE_DIAMETER, HOLE_DEPTH)
cutter = s3d.at(cutter, z=-HOLE_DEPTH)
s3d.cut(channel, s3d.at(cutter, on=frames))