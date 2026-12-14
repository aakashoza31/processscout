import sand3d as s3d

OUTER_DIAMETER = 80.0
PULLEY_WIDTH = 20.0
WALL_THICKNESS = 4.0
THROUGH_HOLE_DIAMETER = 6.0
KEYWAY_WIDTH = 10.0
KEYWAY_DEPTH = 6.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
hole_center_radius = inner_radius + WALL_THICKNESS / 2
cavity_depth = PULLEY_WIDTH - 2 * WALL_THICKNESS
cutter_depth = PULLEY_WIDTH + 2 * WALL_THICKNESS
keyway_center_x = inner_radius + KEYWAY_DEPTH / 2

pulley = s3d.cylinder("pulley", OUTER_DIAMETER, PULLEY_WIDTH)
cavity = s3d.at(s3d.cylinder("cavity", inner_radius * 2, cavity_depth), z=WALL_THICKNESS)
s3d.cut(pulley, cavity)
s3d.hole(pulley, THROUGH_HOLE_DIAMETER, on=s3d.ring(3, hole_center_radius))
keyway = s3d.box("keyway cutter", KEYWAY_DEPTH, KEYWAY_WIDTH, cutter_depth)
s3d.cut(pulley, s3d.at(keyway, x=keyway_center_x, z=(PULLEY_WIDTH - cutter_depth) / 2))