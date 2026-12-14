import sand3d as s3d

OUTER_DIAMETER = 70.0
KNOB_LENGTH = 30.0
WALL_THICKNESS = 1.5
GRIP_WIDTH = 15.0
GRIP_HEIGHT = 10.0
GRIP_DEPTH = 5.0
CLEARANCE_HOLE_DIAMETER = 4.0
HOLE_ROWS = 2
HOLE_COLUMNS = 5
CENTRAL_THREAD_DIAMETER = 8.0
CHAMFER_DISTANCE = 0.8

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
hole_pattern_radius = outer_radius - WALL_THICKNESS - CLEARANCE_HOLE_DIAMETER
cutter_extra_depth = WALL_THICKNESS + CHAMFER_DISTANCE
cavity_height = KNOB_LENGTH - 2 * WALL_THICKNESS
central_thread_length = KNOB_LENGTH - 2 * WALL_THICKNESS
body = s3d.cylinder("knob", OUTER_DIAMETER, KNOB_LENGTH)
s3d.chamfer(body, CHAMFER_DISTANCE, angle=45)
grip = s3d.at(s3d.box("grip", GRIP_DEPTH, GRIP_WIDTH, GRIP_HEIGHT), x=outer_radius - GRIP_DEPTH / 4, z=0)
s3d.join(body, grip)
cavity = s3d.at(s3d.cylinder("cavity", 2 * inner_radius, cavity_height), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, CLEARANCE_HOLE_DIAMETER, depth=KNOB_LENGTH + 2 * cutter_extra_depth, on=s3d.ring(HOLE_ROWS * HOLE_COLUMNS, hole_pattern_radius))
insert = s3d.at(s3d.cylinder("central insert", CENTRAL_THREAD_DIAMETER, central_thread_length), z=WALL_THICKNESS)
s3d.join(body, insert)