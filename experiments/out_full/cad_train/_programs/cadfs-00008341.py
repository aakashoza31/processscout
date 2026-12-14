import sand3d as s3d
import math

OUTER_RADIUS = 100.34
THICKNESS = 25
OCTAGON_X = -35.78
OCTAGON_Y = -42.85
OCTAGON_RADIUS = math.hypot(OCTAGON_X, OCTAGON_Y)
OCTAGON_ANGLE = math.degrees(math.atan2(OCTAGON_Y, OCTAGON_X))
HEXAGON_X = 54.99
HEXAGON_Y = 64.69
HEXAGON_RADIUS = math.hypot(HEXAGON_X, HEXAGON_Y)
HEXAGON_ANGLE = math.degrees(math.atan2(HEXAGON_Y, HEXAGON_X))
RECESS_DEPTH = 5

part = s3d.cylinder("ParametricPart", 2 * OUTER_RADIUS, THICKNESS)
octagon = s3d.extrude("octagonal tool", s3d.polygon(8, 2 * OCTAGON_RADIUS), THICKNESS + 2)
octagon = s3d.at(octagon, z=-1, rz=OCTAGON_ANGLE)
s3d.cut(part, octagon)
hexagon = s3d.extrude("hexagonal tool", s3d.polygon(6, 2 * HEXAGON_RADIUS), RECESS_DEPTH + 1)
hexagon = s3d.at(hexagon, z=-0.5, rz=HEXAGON_ANGLE)
s3d.cut(part, hexagon)