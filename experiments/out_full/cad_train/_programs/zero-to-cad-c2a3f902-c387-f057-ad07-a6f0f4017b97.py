import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 50.0
OUTER_HEIGHT = 15.0
CORNER_RADIUS = 6.0
WALL_THICKNESS = 4.0
CENTRAL_HOLE_DIA = 20.0
NOTCH_WIDTH = 12.0
NOTCH_DEPTH = 2.0

result = s3d.extrude("Enclosure", s3d.rect(OUTER_WIDTH, OUTER_DEPTH, r=CORNER_RADIUS), OUTER_HEIGHT)
cavity_width = OUTER_WIDTH - 2 * WALL_THICKNESS
cavity_depth = OUTER_DEPTH - 2 * WALL_THICKNESS
cavity_height = OUTER_HEIGHT - 2 * WALL_THICKNESS
cavity_radius = CORNER_RADIUS - WALL_THICKNESS
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(cavity_width, cavity_depth, r=cavity_radius), cavity_height), z=WALL_THICKNESS)
s3d.cut(result, cavity)
notch_cutter_depth = OUTER_HEIGHT + WALL_THICKNESS
side_x = OUTER_WIDTH / 2 - notch_cutter_depth / 2 + WALL_THICKNESS / 2
side_y = OUTER_DEPTH / 2 - notch_cutter_depth / 2 + WALL_THICKNESS / 2
x_tool = s3d.box("SideNotchX", notch_cutter_depth, NOTCH_WIDTH, NOTCH_DEPTH)
y_tool = s3d.box("SideNotchY", NOTCH_WIDTH, notch_cutter_depth, NOTCH_DEPTH)
s3d.cut(result, s3d.at(x_tool, x=side_x, z=OUTER_HEIGHT / 2 - NOTCH_DEPTH / 2), s3d.at(s3d.copy(x_tool), x=-side_x, z=OUTER_HEIGHT / 2 - NOTCH_DEPTH / 2), s3d.at(y_tool, y=side_y, z=OUTER_HEIGHT / 2 - NOTCH_DEPTH / 2), s3d.at(s3d.copy(y_tool), y=-side_y, z=OUTER_HEIGHT / 2 - NOTCH_DEPTH / 2))
s3d.hole(result, CENTRAL_HOLE_DIA)