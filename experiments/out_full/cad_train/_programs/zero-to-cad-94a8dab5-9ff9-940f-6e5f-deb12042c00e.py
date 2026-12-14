import sand3d as s3d

BRACKET_WIDTH = 70
BRACKET_HEIGHT = 40
BRACKET_THICKNESS = 10
WALL_THICKNESS = 2
HINGE_PIN_DIAMETER = 8
HINGE_PIN_OFFSET = 20
MOUNTING_PLATE_WIDTH = 60
MOUNTING_PLATE_HEIGHT = 30
MOUNTING_PLATE_DEPTH = 5
MOUNTING_HOLE_DIAMETER = 4
MOUNTING_HOLE_SPACING = 20
CHAMFER_SIZE = 0.5

hinge_pin_x = -BRACKET_WIDTH / 2 + HINGE_PIN_OFFSET
inner_half_width = BRACKET_WIDTH / 2 - WALL_THICKNESS
inner_half_height = BRACKET_HEIGHT / 2 - WALL_THICKNESS
floor_thickness = WALL_THICKNESS
cavity_depth = BRACKET_THICKNESS - floor_thickness + WALL_THICKNESS
through_hole_depth = BRACKET_THICKNESS + WALL_THICKNESS
hinge_collar_outer_diameter = HINGE_PIN_DIAMETER + 2 * WALL_THICKNESS
hinge_collar_height = WALL_THICKNESS + MOUNTING_PLATE_DEPTH / 2

bracket = s3d.extrude("Bracket", s3d.rect(BRACKET_WIDTH, BRACKET_HEIGHT, chamfer=CHAMFER_SIZE), BRACKET_THICKNESS)
cavity_tool = s3d.at(s3d.extrude("Cavity", s3d.rect(2 * inner_half_width, 2 * inner_half_height), cavity_depth), z=floor_thickness)
s3d.cut(bracket, cavity_tool)
s3d.hole(bracket, HINGE_PIN_DIAMETER, on=(hinge_pin_x, 0))
collar = s3d.at(s3d.cylinder("Hinge collar", hinge_collar_outer_diameter, hinge_collar_height), x=hinge_pin_x, z=floor_thickness)
s3d.join(bracket, collar)
s3d.hole(bracket, HINGE_PIN_DIAMETER, on=(hinge_pin_x, 0))
s3d.hole(bracket, MOUNTING_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNTING_HOLE_SPACING))