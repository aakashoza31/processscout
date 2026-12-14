import sand3d as s3d
import math

OUTER_RADIUS = 312
EXTRUSION_DEPTH = 12
CORNER_OFFSET = OUTER_RADIUS * (math.sqrt(2) - 1)
SIDE_COUNT = 8

plate = s3d.extrude("OctagonalPlate", s3d.polygon(SIDE_COUNT, 2 * OUTER_RADIUS / math.cos(math.pi / SIDE_COUNT)), EXTRUSION_DEPTH)
plate = s3d.at(plate, rz=180 / SIDE_COUNT)
