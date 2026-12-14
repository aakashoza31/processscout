import sand3d as s3d
import math

OUTER_DIAMETER = 30.0
HEIGHT = 15.0
SHELL_THICKNESS = 0.7
SPRING_CAVITY_DIAMETER = 8.0
SPRING_CAVITY_DEPTH = 3.0
CHAMFER_DISTANCE = 0.5

outer_apothem = OUTER_DIAMETER / 2 * math.cos(math.pi / 6)
inner_apothem = outer_apothem - SHELL_THICKNESS
inner_diameter = 2 * inner_apothem / math.cos(math.pi / 6)
outer = s3d.extrude("NutCage", s3d.polygon(6, OUTER_DIAMETER), HEIGHT)
s3d.chamfer(outer, CHAMFER_DISTANCE, edges="side")
inner = s3d.at(s3d.extrude("InteriorCutter", s3d.polygon(6, inner_diameter), HEIGHT - 2 * SHELL_THICKNESS), z=SHELL_THICKNESS)
s3d.chamfer(inner, CHAMFER_DISTANCE, edges="side")
s3d.cut(outer, inner)
s3d.hole(outer, SPRING_CAVITY_DIAMETER, depth=SPRING_CAVITY_DEPTH, on=outer.face("top"))