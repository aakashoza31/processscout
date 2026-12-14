import sand3d as s3d
import math

FLANGE_WIDTH = 60.0
FLANGE_DEPTH = 40.0
SOCKET_OUTER_RADIUS = 30.0
WALL_THICKNESS = 2.0
HEIGHT = 40.0
CHAMFER = 1.0
HOLE_DIAMETER = 5.0
INNER_RADIUS = SOCKET_OUTER_RADIUS - WALL_THICKNESS
HOLE_ARRAY_RADIUS = SOCKET_OUTER_RADIUS - WALL_THICKNESS / 2
HOLE_COUNT = 5
HOLE_ARRAY_ANGLE = 72

socket = s3d.cylinder("socket", 2 * SOCKET_OUTER_RADIUS, HEIGHT)
flange = s3d.at(s3d.box("flange", FLANGE_WIDTH, FLANGE_DEPTH, HEIGHT), x=-FLANGE_WIDTH / 2, y=-FLANGE_DEPTH / 2)
s3d.join(socket, flange)
s3d.hole(socket, 2 * INNER_RADIUS)
side_hole = s3d.at(s3d.cylinder("side hole", HOLE_DIAMETER, WALL_THICKNESS + 2), x=0, y=0, z=HEIGHT / 2, ry=90)
side_frames = s3d.ring(HOLE_COUNT, HOLE_ARRAY_RADIUS, start=0, angle=HOLE_COUNT * HOLE_ARRAY_ANGLE).turn(rx=90)
s3d.cut(socket, s3d.at(side_hole, on=side_frames))