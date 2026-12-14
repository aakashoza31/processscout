import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 2.0
PIPE_LENGTH = 60.0
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 4.0
HOLE_COUNT = 6
CAP_HEIGHT = 5.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
mid_radius = (outer_radius + inner_radius) / 2
cap_radius = outer_radius * 0.8
inner_cavity_height = PIPE_LENGTH - 2 * WALL_THICKNESS

pipe = s3d.extrude("HexagonalPipe", s3d.polygon(6, OUTER_DIAMETER), PIPE_LENGTH)
cavity = s3d.at(s3d.extrude("inner cavity", s3d.polygon(6, 2 * inner_radius), inner_cavity_height), z=WALL_THICKNESS)
s3d.cut(pipe, cavity)
s3d.chamfer(pipe, CHAMFER_DISTANCE, angle=20.0)
cap = s3d.at(s3d.cylinder("cap", 2 * cap_radius, CAP_HEIGHT), z=PIPE_LENGTH)
s3d.join(pipe, cap)
s3d.hole(pipe, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, mid_radius))