import sand3d as s3d

OUTER_DIAMETER = 70.0
WALL_THICKNESS = 5.0
LENGTH = 80.0
INLET_CHAMFER = 2.0
SPLINE_COUNT = 6
SPLINE_HEIGHT = 4.0
SPLINE_WIDTH = 2.0
RIB_LENGTH_FACTOR = 0.9
HOLE_DIAMETER = 6.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
rib_length = LENGTH * RIB_LENGTH_FACTOR
rib_start_z = (LENGTH - rib_length) / 2
hole_radius = outer_radius - WALL_THICKNESS / 2

housing = s3d.cylinder("housing", OUTER_DIAMETER, LENGTH)
cavity = s3d.at(s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(housing, cavity)
rib = s3d.box("rib", SPLINE_HEIGHT, SPLINE_WIDTH, rib_length)
ribs = s3d.at(rib, on=s3d.ring(SPLINE_COUNT, inner_radius + SPLINE_HEIGHT/2).move(z=rib_start_z))
s3d.join(housing, ribs)
s3d.hole(housing, HOLE_DIAMETER, depth=LENGTH + WALL_THICKNESS, on=s3d.ring(3, hole_radius).move(z=LENGTH/2))
s3d.chamfer(housing, INLET_CHAMFER, edges="bottom")