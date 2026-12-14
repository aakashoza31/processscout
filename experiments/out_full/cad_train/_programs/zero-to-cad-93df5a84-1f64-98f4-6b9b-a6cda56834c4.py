import sand3d as s3d
OUTER_DIAMETER = 70.0
WALL_THICKNESS = 3.0
BASE_THICKNESS = 5.0
RIDGE_HEIGHT = 2.0
RIDGE_THICKNESS = 1.0
FILLET_RADIUS = 0.8
HOLE_DIAMETER = 4.0
CBORE_DIAMETER = 6.0
CBORE_DEPTH = 2.0
HOLE_ANGLE_1 = 45.0
HOLE_ANGLE_2 = 135.0
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
ridge_outer_radius = outer_radius + RIDGE_THICKNESS
ridge_inner_radius = outer_radius
hole_radius = (outer_radius + inner_radius) / 2
body = s3d.tube("body", OUTER_DIAMETER, OUTER_DIAMETER - 2 * WALL_THICKNESS, BASE_THICKNESS)
ridge = s3d.tube("ridge", 2 * ridge_outer_radius, 2 * ridge_inner_radius, BASE_THICKNESS + RIDGE_HEIGHT)
s3d.join(body, ridge)
s3d.hole(body, HOLE_DIAMETER, depth=BASE_THICKNESS, on=s3d.ring(2, hole_radius, start=HOLE_ANGLE_1, angle=HOLE_ANGLE_2 - HOLE_ANGLE_1))
s3d.hole(body, HOLE_DIAMETER, cbore=(CBORE_DIAMETER, CBORE_DEPTH), on=s3d.ring(2, hole_radius, start=HOLE_ANGLE_1, angle=HOLE_ANGLE_2 - HOLE_ANGLE_1))