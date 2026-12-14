import sand3d as s3d
OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
HEIGHT = 30.0
OIL_GROOVE_WIDTH = 12.0
OIL_GROOVE_DEPTH = 2.0
OIL_GROOVE_ANGLE = 120.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_MARGIN = 3.0
CHAMFER_SIZE = 1.0
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
oil_groove_radius = inner_radius - OIL_GROOVE_DEPTH / 2
hole_center_radius = inner_radius - OIL_GROOVE_DEPTH - HOLE_OFFSET_MARGIN
groove_arc_length = (OIL_GROOVE_ANGLE / 360) * 2 * 3.14 * inner_radius
body = s3d.cylinder("Housing", OUTER_DIAMETER, HEIGHT)
cavity = s3d.at(s3d.cylinder("cavity", 2 * inner_radius, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
slot = s3d.at(s3d.box("oil groove", OIL_GROOVE_DEPTH, groove_arc_length, HEIGHT), y=oil_groove_radius, z=-HEIGHT/2)
s3d.cut(body, slot)
s3d.hole(body, HOLE_DIAMETER, depth=HEIGHT + WALL_THICKNESS, on=s3d.ring(3, hole_center_radius).move(z=HEIGHT))
s3d.chamfer(body, CHAMFER_SIZE, edges="top", angle=45)
