import sand3d as s3d
import math
OUTER_DIAMETER = 30.0
NUT_HEIGHT = 12.0
BOLT_DIAMETER = 10.0
CLEARANCE = 0.5
HOLE_DIAMETER = BOLT_DIAMETER + 2 * CLEARANCE
SHELL_THICKNESS = 0.7
CHAMFER_DISTANCE = 0.2
OUTER_RADIUS = OUTER_DIAMETER / 2
INNER_RADIUS = (OUTER_RADIUS * math.cos(math.pi / 6) - SHELL_THICKNESS) / math.cos(math.pi / 6)
CAVITY_HEIGHT = NUT_HEIGHT - 2 * SHELL_THICKNESS
body = s3d.at(s3d.extrude("nut", s3d.polygon(6, OUTER_DIAMETER), NUT_HEIGHT), rz=90)
cavity = s3d.at(s3d.extrude("cavity", s3d.polygon(6, 2 * INNER_RADIUS), CAVITY_HEIGHT), rz=90, z=SHELL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, HOLE_DIAMETER)
s3d.chamfer(body, CHAMFER_DISTANCE)