import sand3d as s3d
import math

OUTER_APOTHEM = 30.0
INNER_APOTHEM = 7.5
DEPTH = 20.0

outer = s3d.extrude("outer", s3d.polygon(6, 4 * OUTER_APOTHEM / math.sqrt(3)), DEPTH)
inner = s3d.extrude("inner", s3d.polygon(6, 4 * INNER_APOTHEM / math.sqrt(3)), DEPTH)
inner = s3d.at(inner, rz=-30)
outer = s3d.at(outer, rz=-30)
s3d.cut(outer, inner)