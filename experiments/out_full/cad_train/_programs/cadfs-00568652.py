import sand3d as s3d

FRAME_SIDE = 2438.4
RAIL_WIDTH = 177.8
FRAME_DEPTH = 177.8
FRAME_OFFSET = 25.4
CROSSBAR_WIDTH = 406.4
CROSSBAR_THICKNESS = 25.4
CROSSBAR_HEIGHT = 812.8

INNER_SIDE = FRAME_SIDE - 2 * RAIL_WIDTH
FRAME_CENTER = FRAME_SIDE / 2
RAIL_CENTER = RAIL_WIDTH / 2
DEPTH_CENTER = FRAME_OFFSET + FRAME_DEPTH / 2

front_left = s3d.at(s3d.box("Front vertical rail", RAIL_WIDTH, FRAME_DEPTH, FRAME_SIDE), x=RAIL_CENTER - FRAME_CENTER, y=DEPTH_CENTER - FRAME_CENTER)
front_right = s3d.at(s3d.box("Front vertical rail", RAIL_WIDTH, FRAME_DEPTH, FRAME_SIDE), x=FRAME_SIDE - RAIL_CENTER - FRAME_CENTER, y=DEPTH_CENTER - FRAME_CENTER)
front_bottom = s3d.at(s3d.box("Front horizontal rail", INNER_SIDE, FRAME_DEPTH, RAIL_WIDTH), y=DEPTH_CENTER - FRAME_CENTER)
front_top = s3d.at(s3d.box("Front horizontal rail", INNER_SIDE, FRAME_DEPTH, RAIL_WIDTH), y=DEPTH_CENTER - FRAME_CENTER, z=FRAME_SIDE - RAIL_WIDTH)
side_left = s3d.at(s3d.box("Side vertical rail", FRAME_DEPTH, RAIL_WIDTH, FRAME_SIDE), x=DEPTH_CENTER - FRAME_CENTER, y=RAIL_CENTER - FRAME_CENTER)
side_right = s3d.at(s3d.box("Side vertical rail", FRAME_DEPTH, RAIL_WIDTH, FRAME_SIDE), x=DEPTH_CENTER - FRAME_CENTER, y=FRAME_SIDE - RAIL_CENTER - FRAME_CENTER)
side_bottom = s3d.at(s3d.box("Side horizontal rail", FRAME_DEPTH, INNER_SIDE, RAIL_WIDTH), x=DEPTH_CENTER - FRAME_CENTER)
side_top = s3d.at(s3d.box("Side horizontal rail", FRAME_DEPTH, INNER_SIDE, RAIL_WIDTH), x=DEPTH_CENTER - FRAME_CENTER, z=FRAME_SIDE - RAIL_WIDTH)
crossbar = s3d.at(s3d.box("Crossbar", CROSSBAR_WIDTH, FRAME_SIDE - 2 * FRAME_OFFSET, CROSSBAR_THICKNESS), z=CROSSBAR_HEIGHT + CROSSBAR_THICKNESS / 2)
frame = s3d.join(front_left, front_right, front_bottom, front_top, side_left, side_right, side_bottom, side_top, crossbar)