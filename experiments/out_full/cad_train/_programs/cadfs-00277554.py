import sand3d as s3d
import math

OUTER_RADIUS = 127.0
PLATE_THICKNESS = 6.35
SCALLOP_COUNT = 24
SCALLOP_DEPTH = 12.0
SCALLOP_HALF_WIDTH = 4.0

plate = s3d.extrude("ScallopedPlate", s3d.circle(OUTER_RADIUS * 2), PLATE_THICKNESS)
half_width = OUTER_RADIUS * math.sin(math.radians(SCALLOP_HALF_WIDTH))
notch = s3d.extrude("scallop tool", s3d.poly([
    (OUTER_RADIUS - SCALLOP_DEPTH, -half_width),
    (OUTER_RADIUS + SCALLOP_DEPTH, -half_width),
    (OUTER_RADIUS + SCALLOP_DEPTH, half_width),
    (OUTER_RADIUS - SCALLOP_DEPTH, half_width),
]), PLATE_THICKNESS)
notches = s3d.at(notch, on=s3d.ring(SCALLOP_COUNT, 0))
s3d.cut(plate, notches)