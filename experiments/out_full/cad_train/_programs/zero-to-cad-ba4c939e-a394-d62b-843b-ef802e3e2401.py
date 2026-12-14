import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 2.0
LENGTH = 30.0
HOLE_DIAMETER = 4.0
CHAMFER_DISTANCE = 0.5
NUM_SIDES = 6

outer = s3d.extrude("outer", s3d.polygon(NUM_SIDES, OUTER_DIAMETER), LENGTH)
s3d.chamfer(outer, CHAMFER_DISTANCE, edges="side")
inner_apothem = OUTER_DIAMETER / 2 * 0.866 - WALL_THICKNESS
inner_diameter = 2 * inner_apothem / 0.866
cavity = s3d.extrude("cavity", s3d.polygon(NUM_SIDES, inner_diameter), LENGTH - 2 * WALL_THICKNESS)
s3d.at(cavity, z=WALL_THICKNESS)
s3d.chamfer(cavity, CHAMFER_DISTANCE, edges="side")
s3d.cut(outer, cavity)
s3d.hole(outer, HOLE_DIAMETER, on=s3d.ring(NUM_SIDES, OUTER_DIAMETER / 2 - WALL_THICKNESS / 2), depth=LENGTH)
