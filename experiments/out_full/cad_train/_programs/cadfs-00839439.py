import sand3d as s3d
import math

DIAMETER = 2.0 * 4.1275
DEPTH = 12.7
START_OFFSET = 25.4
FILLET_RADIUS = 0.762

part = s3d.cylinder("FilletedExtrusion", DIAMETER, DEPTH)
part = s3d.at(part, z=START_OFFSET)
part = s3d.fillet(part, FILLET_RADIUS, edges="top bottom")