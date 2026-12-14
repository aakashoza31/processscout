import sand3d as s3d

OUTER_WIDTH = 80
OUTER_DEPTH = 60
HEIGHT = 30
WALL_THICKNESS = 5
INNER_WIDTH = 70
INNER_DEPTH = 50
RIB_WIDTH = 3
RIB_HEIGHT = 20
RIB_DEPTH = 2
RIB_SPACING = 8
CLEARANCE_DIAMETER = 10
CHAMFER = 1.5

CAVITY_WIDTH = INNER_WIDTH - 2 * WALL_THICKNESS
CAVITY_DEPTH = INNER_DEPTH - 2 * WALL_THICKNESS
COUNT_X = (INNER_WIDTH - 2 * WALL_THICKNESS) // RIB_SPACING
COUNT_Y = (INNER_DEPTH - 2 * WALL_THICKNESS) // RIB_SPACING

body = s3d.box("SocketBody", OUTER_WIDTH, OUTER_DEPTH, HEIGHT)
s3d.chamfer(body, CHAMFER, edges="bottom")
cavity = s3d.at(s3d.box("Cavity", CAVITY_WIDTH, CAVITY_DEPTH, HEIGHT), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, CLEARANCE_DIAMETER)

front_y = INNER_DEPTH / 2 - WALL_THICKNESS - RIB_DEPTH / 2
x_frames = s3d.grid(COUNT_X, 1, RIB_SPACING)
front_ribs = s3d.at(s3d.box("FrontRib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), on=x_frames.move(y=front_y), z=WALL_THICKNESS)
back_ribs = s3d.at(s3d.box("BackRib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), on=x_frames.move(y=-front_y), z=WALL_THICKNESS)
y_frames = s3d.grid(1, COUNT_Y, 0, RIB_SPACING)
side_x = INNER_WIDTH / 2 - WALL_THICKNESS - RIB_DEPTH / 2
left_ribs = s3d.at(s3d.box("LeftRib", RIB_DEPTH, RIB_WIDTH, RIB_HEIGHT), on=y_frames.move(x=-side_x), z=WALL_THICKNESS)
right_ribs = s3d.at(s3d.box("RightRib", RIB_DEPTH, RIB_WIDTH, RIB_HEIGHT), on=y_frames.move(x=side_x), z=WALL_THICKNESS)
s3d.join(body, front_ribs, back_ribs, left_ribs, right_ribs)