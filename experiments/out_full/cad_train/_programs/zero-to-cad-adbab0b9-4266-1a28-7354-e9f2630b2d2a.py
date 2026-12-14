import sand3d as s3d
import math

PIPE_OUTER_DIA = 30.0
PIPE_WALL_THK = 2.0
PIPE_LENGTH = 80.0
TURNS = 3.0
CHAMFER_DIST = 1.0
FILLET_RADIUS = 2.0
V_CAVITY_DEPTH = 8.0
V_CAVITY_WIDTH = 20.0
V_CAVITY_LENGTH = PIPE_LENGTH * 0.6

pipe = s3d.cylinder("Pipe", PIPE_OUTER_DIA, PIPE_LENGTH)
s3d.chamfer(pipe, CHAMFER_DIST, edges="bottom")
s3d.fillet(pipe, FILLET_RADIUS, edges="top")
bore = s3d.at(s3d.cylinder("Inner cavity", PIPE_OUTER_DIA - 2 * PIPE_WALL_THK, PIPE_LENGTH - 2 * PIPE_WALL_THK), z=PIPE_WALL_THK)
s3d.cut(pipe, bore)
v_profile = s3d.poly([(4, 0), (-4, V_CAVITY_WIDTH / 2), (-4, -V_CAVITY_WIDTH / 2)])
cutter = s3d.at(s3d.extrude("V cavity cutter", v_profile, V_CAVITY_LENGTH), x=PIPE_OUTER_DIA / 2 - V_CAVITY_DEPTH / 2, y=0, z=PIPE_LENGTH * 0.2 + V_CAVITY_DEPTH / 2, ry=90)
s3d.cut(pipe, cutter)