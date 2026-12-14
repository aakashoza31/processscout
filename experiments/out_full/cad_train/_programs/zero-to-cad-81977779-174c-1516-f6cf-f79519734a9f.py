import sand3d as s3d

LENGTH = 100.0
WEB_THICKNESS = 8.0
CHANNEL_HEIGHT = 30.0
FLANGE_WIDTH = 12.0
FLANGE_THICKNESS = 6.0
POCKET_WIDTH = 8.0
POCKET_HEIGHT = 4.0
POCKET_DEPTH = 4.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.8
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 6.0

outer_x = WEB_THICKNESS + FLANGE_WIDTH
top_y = CHANNEL_HEIGHT + FLANGE_THICKNESS
rib_bottom = CHANNEL_HEIGHT / 2 - RIB_HEIGHT / 2
rib_top = CHANNEL_HEIGHT / 2 + RIB_HEIGHT / 2
profile = s3d.poly([(0, -FLANGE_THICKNESS), (outer_x - CHAMFER_DISTANCE, -FLANGE_THICKNESS), (outer_x, -FLANGE_THICKNESS + CHAMFER_DISTANCE), (outer_x, -CHAMFER_DISTANCE), (outer_x - CHAMFER_DISTANCE, 0), (WEB_THICKNESS, 0), (WEB_THICKNESS, CHANNEL_HEIGHT), (outer_x - CHAMFER_DISTANCE, CHANNEL_HEIGHT), (outer_x, CHANNEL_HEIGHT + CHAMFER_DISTANCE), (outer_x, top_y - CHAMFER_DISTANCE), (outer_x - CHAMFER_DISTANCE, top_y), (0, top_y), (0, rib_top), (-RIB_THICKNESS, rib_top), (-RIB_THICKNESS, rib_bottom), (0, rib_bottom)])
channel = s3d.extrude("Channel", profile, LENGTH)
pocket_frame = s3d.Frame((outer_x, CHANNEL_HEIGHT + FLANGE_THICKNESS / 2, LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.pocket(channel, s3d.rect(POCKET_HEIGHT, POCKET_WIDTH), depth=POCKET_DEPTH, on=pocket_frame)
s3d.fillet(channel, FILLET_RADIUS, edges="all")