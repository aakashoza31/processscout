import sand3d as s3d
VERTICAL_ARM_LENGTH = 80.0
HORIZONTAL_ARM_LENGTH = 70.0
ARM_THICKNESS = 8.0
STEP_REDUCTION = 4.0
STEP_POSITION = 30.0
BRACKET_WIDTH = 12.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
HOLE_OFFSET_FROM_CORNER = 10.0
NUM_HOLES = 3
CHAMFER_SIZE = 1.0

profile = [(-39.0, -40.0), (-39.0, 40.0), (-1.0, 40.0), (-1.0, 36.0), (39.0, 36.0), (39.0, -40.0)]
bracket = s3d.extrude("LBracket", s3d.poly(profile, chamfer=CHAMFER_SIZE), BRACKET_WIDTH)
s3d.hole(bracket, HOLE_DIAMETER, on=[(-35.0, -30.0), (-35.0, -10.0), (-35.0, 10.0)])