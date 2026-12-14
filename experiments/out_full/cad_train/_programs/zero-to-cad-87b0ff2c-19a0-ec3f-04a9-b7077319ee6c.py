import sand3d as s3d

OVERALL_WIDTH = 80.0
OVERALL_HEIGHT = 80.0
LEG_THICKNESS = 15.0
BRACKET_THICKNESS = 10.0
WALL_THICKNESS = 2.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 5.0
HOLE_SPACING = 30.0
CHAMFER = 0.5

outer = s3d.extrude("outer vertical", s3d.rect(LEG_THICKNESS, OVERALL_HEIGHT), BRACKET_THICKNESS)
horizontal = s3d.extrude("outer horizontal", s3d.rect(OVERALL_WIDTH, LEG_THICKNESS), BRACKET_THICKNESS)
s3d.join(outer, horizontal)
inner_vertical = s3d.extrude("cavity vertical", s3d.rect(LEG_THICKNESS - 2 * WALL_THICKNESS, OVERALL_HEIGHT - 2 * WALL_THICKNESS), BRACKET_THICKNESS - 2 * WALL_THICKNESS)
inner_horizontal = s3d.extrude("cavity horizontal", s3d.rect(OVERALL_WIDTH - 2 * WALL_THICKNESS, LEG_THICKNESS - 2 * WALL_THICKNESS), BRACKET_THICKNESS - 2 * WALL_THICKNESS)
s3d.join(inner_vertical, inner_horizontal)
s3d.at(inner_vertical, z=WALL_THICKNESS)
s3d.cut(outer, inner_vertical)
s3d.chamfer(outer, CHAMFER, angle=30)