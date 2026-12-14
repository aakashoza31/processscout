import sand3d as s3d
import math

OUTER_RADIUS = 30
WALL_THICKNESS = 5
LENGTH = 80
BORE_RADIUS = 8
COUNTERBORE_EXTRA = 2
COUNTERBORE_DEPTH = 10
CLEARANCE_HOLE_RADIUS = 3
CHAMFER_SIZE = 1
SLOT_WIDTH = 6

outer_apothem = OUTER_RADIUS / 2 * math.cos(math.pi / 6)
inner_apothem = outer_apothem - WALL_THICKNESS
inner_diameter = 2 * inner_apothem / math.cos(math.pi / 6)
body = s3d.extrude("Hexagonal shell", s3d.polygon(6, OUTER_RADIUS), LENGTH)
cavity = s3d.at(s3d.extrude("Shell cavity", s3d.polygon(6, inner_diameter), LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, 2 * BORE_RADIUS, cbore=(2 * (BORE_RADIUS + COUNTERBORE_EXTRA), COUNTERBORE_DEPTH))