import sand3d as s3d
import math

OUTER_APOTHEM = 34.925
WALL_THICKNESS = 6.477
INNER_APOTHEM = OUTER_APOTHEM - WALL_THICKNESS
EXTRUSION_DEPTH = 27.94
HOLE_RADIUS = 9.525
HOLE_DEPTH = 5.334
HOLE_CENTER_HEIGHT = 10.7315

body = s3d.at(s3d.extrude("Body", s3d.polygon(6, 2 * OUTER_APOTHEM / math.cos(math.pi / 6)), EXTRUSION_DEPTH), rz=30)
cavity = s3d.at(s3d.extrude("Cavity", s3d.polygon(6, 2 * INNER_APOTHEM / math.cos(math.pi / 6)), EXTRUSION_DEPTH - WALL_THICKNESS + WALL_THICKNESS), z=-WALL_THICKNESS, rz=30)
s3d.cut(body, cavity)
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.Frame((OUTER_APOTHEM, 0, HOLE_CENTER_HEIGHT), normal=(1, 0, 0)))