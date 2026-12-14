import sand3d as s3d
import math
RADIUS = 20.42
DEPTH = 50.8
FILLET_RADIUS = 5.08
body = s3d.revolve("FilletedCylinder", [(0, 0), (RADIUS, 0), (RADIUS, DEPTH - FILLET_RADIUS), s3d.tangent_arc((RADIUS - FILLET_RADIUS, DEPTH)), (0, DEPTH)])