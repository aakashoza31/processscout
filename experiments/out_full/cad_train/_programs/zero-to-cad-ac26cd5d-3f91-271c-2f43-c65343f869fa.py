import sand3d as s3d
import math

OUTER_DIAMETER = 100.0
TUBE_LENGTH = 80.0
WALL_THICKNESS = 2.0
HOLE_DIAMETER = 6.0
CHAMFER_DISTANCE = 0.5
outer_radius = OUTER_DIAMETER / 2
outer_apothem = outer_radius * math.cos(math.pi / 6)
inner_apothem = outer_apothem - WALL_THICKNESS
inner_diameter = 2 * inner_apothem / math.cos(math.pi / 6)
body = s3d.extrude("HexagonalTube", s3d.polygon(6, OUTER_DIAMETER), TUBE_LENGTH)
cavity = s3d.extrude("Cavity", s3d.polygon(6, inner_diameter), TUBE_LENGTH - 2 * WALL_THICKNESS)
s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, HOLE_DIAMETER, depth=TUBE_LENGTH)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="all")