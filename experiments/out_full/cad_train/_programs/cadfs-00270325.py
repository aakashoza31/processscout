import sand3d as s3d
import math
INNER_APOTHEM = 12.7
OUTER_APOTHEM = 20.44
EXTRUSION_DEPTH = 50.8
SIDE_COUNT = 6
TWO = 2
inner_radius = TWO * INNER_APOTHEM / math.sqrt(3)
outer_radius = TWO * OUTER_APOTHEM / math.sqrt(3)
outer = s3d.at(s3d.extrude("HexagonalPrismaticShell", s3d.polygon(SIDE_COUNT, TWO * outer_radius), EXTRUSION_DEPTH), rz=90)
inner = s3d.at(s3d.extrude("inner", s3d.polygon(SIDE_COUNT, TWO * inner_radius), EXTRUSION_DEPTH), rz=90)
s3d.cut(outer, inner)