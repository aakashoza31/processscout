import sand3d as s3d
import math

PIPE_LENGTH = 80.0
OUTER_RADIUS = 30.0
WALL_THICKNESS = 2.0
GROOVE_WIDTH = 20.0
GROOVE_LENGTH = 20.0
GROOVE_DEPTH = WALL_THICKNESS
SCREW_HOLE_DIA = 4.0
CHAMFER_SIZE = 1.0

pipe = s3d.cylinder("pipe", 2 * OUTER_RADIUS, PIPE_LENGTH)
s3d.chamfer(pipe, CHAMFER_SIZE, edges=["top", "bottom"], angle=30.0)
inner = s3d.at(s3d.cylinder("inner", 2 * (OUTER_RADIUS - WALL_THICKNESS), PIPE_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(pipe, inner)
groove = s3d.at(s3d.box("groove", GROOVE_WIDTH, GROOVE_LENGTH, GROOVE_DEPTH), x=OUTER_RADIUS, z=PIPE_LENGTH / 2 - GROOVE_LENGTH / 2)
s3d.cut(pipe, groove)
s3d.hole(pipe, SCREW_HOLE_DIA, depth=2 * OUTER_RADIUS, on=s3d.ring(3, OUTER_RADIUS - WALL_THICKNESS / 2, on=s3d.Frame((0, 0, PIPE_LENGTH / 2)).turn(ry=90)) )