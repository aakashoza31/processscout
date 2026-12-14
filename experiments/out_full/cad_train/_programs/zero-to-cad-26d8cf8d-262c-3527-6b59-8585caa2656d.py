import sand3d as s3d
import math
OUTER_DIAMETER = 30.0
LENGTH = 80.0
WALL_THICKNESS = 4.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 2.0
FILLET_RADIUS = 2.0
ETCH_DEPTH = 0.3
ETCH_WIDTH = 3.0
ETCH_COUNT = 5
OUTER_RADIUS = OUTER_DIAMETER / 2.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
CAVITY_LENGTH = LENGTH - 2.0 * WALL_THICKNESS
socket = s3d.cylinder("socket", OUTER_DIAMETER, LENGTH)
cavity = s3d.at(s3d.cylinder("cavity", 2.0 * INNER_RADIUS, CAVITY_LENGTH), z=WALL_THICKNESS)
s3d.cut(socket, cavity)
groove = s3d.at(s3d.box("groove", GROOVE_WIDTH, GROOVE_DEPTH, LENGTH), x=OUTER_RADIUS - GROOVE_DEPTH / 2.0)
s3d.cut(socket, groove)
s3d.chamfer(socket, FILLET_RADIUS, angle=45)
notch = s3d.at(s3d.box("etch notch", ETCH_WIDTH, ETCH_DEPTH, ETCH_DEPTH), x=INNER_RADIUS - ETCH_DEPTH / 2.0)
s3d.cut(socket, s3d.at(s3d.copy(notch), z=LENGTH / 6.0), s3d.at(s3d.copy(notch), z=2.0 * LENGTH / 6.0), s3d.at(s3d.copy(notch), z=3.0 * LENGTH / 6.0), s3d.at(s3d.copy(notch), z=4.0 * LENGTH / 6.0), s3d.at(s3d.copy(notch), z=5.0 * LENGTH / 6.0))