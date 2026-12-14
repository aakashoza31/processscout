import sand3d as s3d
import math

OUTER_RADIUS = 30.0
WALL_THICKNESS = 2.0
EXTRUSION_DEPTH = 60.0
SIDE_COUNT = 6

outer_apothem = OUTER_RADIUS * math.cos(math.pi / SIDE_COUNT)
inner_apothem = outer_apothem - WALL_THICKNESS
inner_radius = inner_apothem / math.cos(math.pi / SIDE_COUNT)

outer = s3d.extrude("outer shell", s3d.polygon(SIDE_COUNT, 2 * OUTER_RADIUS), EXTRUSION_DEPTH)
inner = s3d.extrude("inner void", s3d.polygon(SIDE_COUNT, 2 * inner_radius), EXTRUSION_DEPTH)
s3d.cut(outer, inner)
