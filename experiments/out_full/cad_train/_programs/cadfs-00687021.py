import sand3d as s3d
import math

APOTHEM = 63.5
EXTRUSION_DEPTH = 635
EXTRUSION_OFFSET = 25.4
SIDE_COUNT = 12
INITIAL_ANGLE_DEGREES = 15

VERTEX_DIAMETER = 2 * APOTHEM / math.cos(math.pi / SIDE_COUNT)

prism = s3d.extrude("ExtrudedDodecagon", s3d.polygon(SIDE_COUNT, VERTEX_DIAMETER), EXTRUSION_DEPTH)
s3d.at(prism, rz=INITIAL_ANGLE_DEGREES)
