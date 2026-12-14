import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 10.0
WALL_THICKNESS = 2.0
BOLT_CIRCLE_DIAMETER = 40.0
BOLT_HOLE_DIAMETER = 5.0
CBORE_DIAMETER = 8.0
CBORE_DEPTH = 2.0
RECESS_DEPTH = 2.0
CHAMFER_DISTANCE = 0.5
BOLT_COUNT = 6

outer = s3d.extrude("Mount plate", s3d.polygon(6, OUTER_DIAMETER), PLATE_THICKNESS)
inner_apothem = OUTER_DIAMETER / 2 * math.cos(math.pi / 6) - WALL_THICKNESS
inner_diameter = 2 * inner_apothem / math.cos(math.pi / 6)
cavity = s3d.at(s3d.extrude("Cavity cutter", s3d.polygon(6, inner_diameter), PLATE_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, cavity)
s3d.hole(outer, BOLT_HOLE_DIAMETER, on=s3d.ring(BOLT_COUNT, BOLT_CIRCLE_DIAMETER / 2), depth=PLATE_THICKNESS)
s3d.chamfer(outer, CHAMFER_DISTANCE, edges="side", angle=30)