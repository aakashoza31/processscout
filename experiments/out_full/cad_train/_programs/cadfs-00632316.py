import sand3d as s3d

OUTER_WIDTH = 120.0
OUTER_DEPTH = 150.0
OUTER_HEIGHT = 60.0
BOTTOM_THICKNESS = 4.0
WALL_THICKNESS = 4.0
REAR_WALL_DEPTH = 30.0
EDGE_RELIEF = 2.0

body = s3d.box("body", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
cavity_width = OUTER_WIDTH - 2 * WALL_THICKNESS
cavity_depth = OUTER_DEPTH - REAR_WALL_DEPTH - WALL_THICKNESS
cavity_height = OUTER_HEIGHT - BOTTOM_THICKNESS
cavity = s3d.at(s3d.box("cavity", cavity_width, cavity_depth, cavity_height + WALL_THICKNESS), x=0, y=(REAR_WALL_DEPTH - WALL_THICKNESS) / 2, z=BOTTOM_THICKNESS)
s3d.cut(body, cavity)
left_relief = s3d.at(s3d.box("left relief", EDGE_RELIEF, OUTER_DEPTH - REAR_WALL_DEPTH, OUTER_HEIGHT), x=-OUTER_WIDTH / 2 + EDGE_RELIEF / 2, y=-(OUTER_DEPTH - REAR_WALL_DEPTH) / 2, z=0)
right_relief = s3d.at(s3d.box("right relief", EDGE_RELIEF, OUTER_DEPTH - REAR_WALL_DEPTH, OUTER_HEIGHT), x=OUTER_WIDTH / 2 - EDGE_RELIEF / 2, y=-(OUTER_DEPTH - REAR_WALL_DEPTH) / 2, z=0)
s3d.cut(body, left_relief, right_relief)
rear_relief = s3d.at(s3d.box("rear relief", OUTER_WIDTH - 2 * EDGE_RELIEF, EDGE_RELIEF, EDGE_RELIEF), y=OUTER_DEPTH / 2 - EDGE_RELIEF / 2, z=OUTER_HEIGHT - EDGE_RELIEF)
s3d.cut(body, rear_relief)