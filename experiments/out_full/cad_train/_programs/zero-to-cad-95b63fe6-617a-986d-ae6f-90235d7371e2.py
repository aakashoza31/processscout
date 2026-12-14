import sand3d as s3d
PIPE_LENGTH = 80.0
OUTER_DIAMETER = 30.0
WALL_THICKNESS = 1.5
HOLE_DIAMETER = 4.0
HELIX_PITCH = 12.0
HOLES_PER_TURN = 8
RIB_HEIGHT = 3.0
RIB_WIDTH = 5.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
inner_length = PIPE_LENGTH - 2 * WALL_THICKNESS
rib_center_x = outer_radius

pipe = s3d.cylinder("Pipe", OUTER_DIAMETER, PIPE_LENGTH)
inner_cavity = s3d.at(s3d.cylinder("Inner cavity", inner_radius * 2, inner_length), z=WALL_THICKNESS)
s3d.cut(pipe, inner_cavity)
rib = s3d.at(s3d.box("Positive rib", RIB_WIDTH, RIB_HEIGHT, PIPE_LENGTH), x=rib_center_x)
rib_opposite = s3d.at(s3d.box("Negative rib", RIB_WIDTH, RIB_HEIGHT, PIPE_LENGTH), x=-rib_center_x)
s3d.join(pipe, rib, rib_opposite)