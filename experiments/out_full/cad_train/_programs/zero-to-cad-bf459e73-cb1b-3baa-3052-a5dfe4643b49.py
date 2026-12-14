import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 40.0
EXTRUDE_DEPTH = 30.0
WALL_THICKNESS = 2.0
INTERIOR_FILLET_RADIUS = 1.5
EXTERIOR_CHAMFER = 0.5
HOLE_DIAMETER = 3.0
HOLE_SPACING_Y = 10.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 10.0
POCKET_THICKNESS = 3.0
STEP_WIDTH = 10.0
STEP_HEIGHT = 5.0

inner_width = OUTER_WIDTH - 2 * WALL_THICKNESS
inner_height = OUTER_HEIGHT - 2 * WALL_THICKNESS
inner_depth = EXTRUDE_DEPTH - 2 * WALL_THICKNESS
outer = s3d.extrude("shell", s3d.poly([(-OUTER_WIDTH / 2, -OUTER_HEIGHT / 2), (OUTER_WIDTH / 2, -OUTER_HEIGHT / 2), (OUTER_WIDTH / 2, OUTER_HEIGHT / 2 - STEP_HEIGHT), (OUTER_WIDTH / 2 - STEP_WIDTH, OUTER_HEIGHT / 2 - STEP_HEIGHT), (OUTER_WIDTH / 2 - STEP_WIDTH, OUTER_HEIGHT / 2), (-OUTER_WIDTH / 2, OUTER_HEIGHT / 2)]), EXTRUDE_DEPTH)
s3d.chamfer(outer, EXTERIOR_CHAMFER, angle=30)
inner = s3d.extrude("cavity", s3d.poly([(-inner_width / 2, -inner_height / 2), (inner_width / 2, -inner_height / 2), (inner_width / 2, inner_height / 2 - STEP_HEIGHT), (inner_width / 2 - STEP_WIDTH, inner_height / 2 - STEP_HEIGHT), (inner_width / 2 - STEP_WIDTH, inner_height / 2), (-inner_width / 2, inner_height / 2)]), inner_depth, on=s3d.Frame((0, 0, WALL_THICKNESS)))
s3d.fillet(inner, INTERIOR_FILLET_RADIUS)
s3d.cut(outer, inner)
s3d.hole(outer, HOLE_DIAMETER, on=[s3d.Frame((0, y, EXTRUDE_DEPTH / 2), normal=(1, 0, 0)) for y in (-HOLE_SPACING_Y, 0, HOLE_SPACING_Y)])
s3d.pocket(outer, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=POCKET_THICKNESS + WALL_THICKNESS, on=outer.face("top"))