import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_WIDTH = 30.0
CHANNEL_HEIGHT = 20.0
WALL_THICKNESS = 2.0
OUTER_FILLET = 3.0
INNER_FILLET = 1.5
CHAMFER_SIZE = 0.8
RIB_HEIGHT = 5.0
RIB_THICKNESS = 1.5
RIB_LENGTH = 40.0
GROOVE_WIDTH = 12.0
GROOVE_DEPTH = 3.0
GROOVE_OFFSET = 20.0
GROOVE_LENGTH = 30.0
CUTTER_CLEARANCE = WALL_THICKNESS
BOOLEAN_MARGIN = CHANNEL_HEIGHT + CUTTER_CLEARANCE

channel = s3d.box("parametric channel", CHANNEL_LENGTH, CHANNEL_WIDTH, CHANNEL_HEIGHT)
s3d.fillet(channel, OUTER_FILLET, edges="all")
cavity_width = CHANNEL_WIDTH - 2 * WALL_THICKNESS
cavity_length = CHANNEL_LENGTH - 2 * WALL_THICKNESS
cavity_height = CHANNEL_HEIGHT - WALL_THICKNESS + CUTTER_CLEARANCE
cavity = s3d.at(s3d.box("open cavity", cavity_length, cavity_width, cavity_height), z=WALL_THICKNESS)
s3d.cut(channel, cavity)
s3d.chamfer(channel, CHAMFER_SIZE, angle=75)
rib_y = -CHANNEL_WIDTH / 2 + WALL_THICKNESS + RIB_THICKNESS / 2
rib = s3d.at(s3d.box("internal rib", RIB_LENGTH, RIB_THICKNESS, RIB_HEIGHT), y=rib_y)
s3d.fillet(rib, INNER_FILLET, edges="all")
s3d.join(channel, rib)
groove_x = -CHANNEL_LENGTH / 2 + GROOVE_OFFSET + GROOVE_LENGTH / 2
groove_cutter_height = GROOVE_DEPTH + CUTTER_CLEARANCE
groove = s3d.at(s3d.box("floor groove cutter", GROOVE_LENGTH, GROOVE_WIDTH, groove_cutter_height), x=groove_x, z=WALL_THICKNESS - GROOVE_DEPTH / 2)
s3d.cut(channel, groove)