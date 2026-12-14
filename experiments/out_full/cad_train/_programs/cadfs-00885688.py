import sand3d as s3d
import math

APOTHEM = 15.0
EXTRUSION_DEPTH = 250.0

body = s3d.extrude("HexagonalExtrusion", s3d.polygon(6, 4.0 * APOTHEM / math.sqrt(3.0)), EXTRUSION_DEPTH)