import sand3d as s3d

LEG_THICKNESS = 8.0
VERTICAL_HEIGHT = 70.0
HORIZONTAL_LENGTH = 50.0
STEP_WIDTH = 30.0
STEP_HEIGHT = 20.0
STEP_EXTENSION = 8.0
HOLE_DIAMETER = 5.0
CBORE_DIAMETER = 8.0
CBORE_DEPTH = 3.0
HOLE_SPACING = 25.0
HOLE_COUNT = 3

vertical = s3d.box("Vertical", LEG_THICKNESS, VERTICAL_HEIGHT, LEG_THICKNESS)
horizontal = s3d.at(s3d.box("Horizontal", HORIZONTAL_LENGTH, LEG_THICKNESS, LEG_THICKNESS), y=-(VERTICAL_HEIGHT + LEG_THICKNESS) / 2)
step = s3d.at(s3d.box("Step", STEP_WIDTH, STEP_HEIGHT, STEP_EXTENSION), z=LEG_THICKNESS)
base = s3d.join(vertical, horizontal, step)

upper_hole = s3d.Frame((0, VERTICAL_HEIGHT / 2, LEG_THICKNESS))
middle_hole = s3d.Frame((0, VERTICAL_HEIGHT / 2 - HOLE_SPACING, LEG_THICKNESS + STEP_EXTENSION))
lower_hole = s3d.Frame((0, VERTICAL_HEIGHT / 2 - 2 * HOLE_SPACING, LEG_THICKNESS))
s3d.hole(base, HOLE_DIAMETER, depth=LEG_THICKNESS + STEP_EXTENSION, on=[upper_hole, middle_hole, lower_hole])
s3d.hole(base, HOLE_DIAMETER, cbore=(CBORE_DIAMETER, CBORE_DEPTH), on=[upper_hole, middle_hole, lower_hole])
s3d.transform(base, y=VERTICAL_HEIGHT / 2 - (VERTICAL_HEIGHT - LEG_THICKNESS) / 2)