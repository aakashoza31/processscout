import sand3d as s3d
LEG_LENGTH = 80.0
LEG_WIDTH = 40.0
CHANNEL_DEPTH = 30.0
WALL_THICKNESS = 1.5
CORNER_CHAMFER = 0.5
BOLT_DIAMETER = 3.0
EDGE_CLEARANCE = 5.0
NUM_BOLTS = 7
BOLT_PITCH = (LEG_LENGTH - 2 * EDGE_CLEARANCE) / (NUM_BOLTS - 1)

outer = s3d.poly([(0, 0), (LEG_LENGTH, 0), (LEG_LENGTH, LEG_WIDTH), (LEG_WIDTH, LEG_WIDTH), (LEG_WIDTH, LEG_LENGTH), (0, LEG_LENGTH)])
body = s3d.extrude("L_channel", outer, CHANNEL_DEPTH)
inner_x_min = WALL_THICKNESS
inner_x_max = LEG_LENGTH - WALL_THICKNESS
inner_y_max = LEG_LENGTH - WALL_THICKNESS
inner_reentrant = LEG_WIDTH - WALL_THICKNESS
inner = s3d.poly([(inner_x_min, WALL_THICKNESS), (inner_x_max, WALL_THICKNESS), (inner_x_max, inner_reentrant), (inner_reentrant, inner_reentrant), (inner_reentrant, inner_y_max), (inner_x_min, inner_y_max)])
cavity = s3d.extrude("Closed_shell_cavity", inner, CHANNEL_DEPTH - 2 * WALL_THICKNESS, on=s3d.Frame((0, 0, WALL_THICKNESS)))
s3d.cut(body, cavity)
s3d.hole(body, BOLT_DIAMETER, on=s3d.grid(NUM_BOLTS, 1, BOLT_PITCH).move(x=LEG_LENGTH / 2, y=LEG_WIDTH / 2))
s3d.chamfer(body, CORNER_CHAMFER, edges="all", angle=30)
s3d.at(body, x=-LEG_LENGTH / 2, y=-LEG_LENGTH / 2)
