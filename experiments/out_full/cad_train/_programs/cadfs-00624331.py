import sand3d as s3d

LEG_LENGTH = 19.05
WALL_THICKNESS = 3.2512
BRACKET_LENGTH = 152.4
END_OFFSET = 66.04
HOLE_AXIS_OFFSET = 9.906
HOLE_DIAMETER = 7.9375
VERTICAL_HOLE_DEPTH = 17.4625
HORIZONTAL_HOLE_DEPTH = 17.4752

outer_x = -LEG_LENGTH / 2
inner_x = outer_x + WALL_THICKNESS
right_x = LEG_LENGTH / 2
profile = s3d.poly([
    (outer_x, 0),
    (right_x, 0),
    (right_x, LEG_LENGTH),
    (inner_x, LEG_LENGTH),
    (inner_x, WALL_THICKNESS),
    (outer_x, WALL_THICKNESS),
])
bracket = s3d.transform(s3d.extrude("L_bracket", profile, BRACKET_LENGTH, both=True), rx=90)
s3d.hole(bracket, HOLE_DIAMETER, depth=VERTICAL_HOLE_DEPTH, on=[
    s3d.Frame((outer_x, -END_OFFSET, HOLE_AXIS_OFFSET), normal=(-1, 0, 0)),
    s3d.Frame((outer_x, END_OFFSET, HOLE_AXIS_OFFSET), normal=(-1, 0, 0)),
])