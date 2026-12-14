import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_WIDTH = 40.0
CHANNEL_HEIGHT = 30.0
WALL_THICKNESS = 3.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 15.0
VENT_DIAMETER = 10.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0

CAVITY_LENGTH = CHANNEL_LENGTH - 2 * WALL_THICKNESS
CAVITY_WIDTH = CHANNEL_WIDTH - 2 * WALL_THICKNESS
CAVITY_HEIGHT = CHANNEL_HEIGHT - 2 * WALL_THICKNESS

channel = s3d.box("Channel", CHANNEL_LENGTH, CHANNEL_WIDTH, CHANNEL_HEIGHT)
s3d.fillet(channel, FILLET_RADIUS, edges="side")
cavity = s3d.box("Cavity", CAVITY_LENGTH, CAVITY_WIDTH, CAVITY_HEIGHT)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(channel, cavity)
rib_y = CHANNEL_WIDTH / 2 - WALL_THICKNESS - RIB_THICKNESS / 2
rib = s3d.box("Rib", CHANNEL_LENGTH - 2 * WALL_THICKNESS, RIB_THICKNESS, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(1, 2, 0, 2 * rib_y), z=0)
s3d.join(channel, ribs)
s3d.hole(channel, VENT_DIAMETER, on=s3d.Frame((0, 0, CHANNEL_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.chamfer(channel, CHAMFER_DISTANCE, edges="top", angle=45)
