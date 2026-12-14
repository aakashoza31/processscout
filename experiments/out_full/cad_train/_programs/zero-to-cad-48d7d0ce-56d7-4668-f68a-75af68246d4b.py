import sand3d as s3d

LEG_LENGTH = 80.0
LEG_HEIGHT = 60.0
PLATE_WIDTH = 20.0
MATERIAL_THICKNESS = 8.0
SHELL_THICKNESS = 1.2
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
HOLE_OFFSET = 15.0
CHAMFER_DISTANCE = 0.8

half_length = LEG_LENGTH / 2
half_height = LEG_HEIGHT / 2
half_width = PLATE_WIDTH / 2
bracket = s3d.extrude("LBracket", s3d.poly([
    (-half_length, -half_width), (-half_width, -half_width),
    (-half_width, -half_height), (half_width, -half_height),
    (half_width, -half_width), (half_length, -half_width),
    (half_length, half_width), (half_width, half_width),
    (half_width, half_height), (-half_width, half_height),
    (-half_width, half_width), (-half_length, half_width),
], chamfer=CHAMFER_DISTANCE), MATERIAL_THICKNESS)
s3d.hole(bracket, HOLE_DIAMETER, on=[(HOLE_OFFSET, 0), (0, HOLE_OFFSET)])