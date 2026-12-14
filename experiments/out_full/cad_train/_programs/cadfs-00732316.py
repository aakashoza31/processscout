import sand3d as s3d

WIDTH = 85.725
HEIGHT = 76.2
PLATE_THICKNESS = 19.05
HOLE_DIAMETER = 50.8
HOLE_CENTER_X = 38.1
HOLE_CENTER_Y = 38.1
LOWER_CUT_HEIGHT = 12.7
CUT_TOP_HEIGHT = 22.225
CUT_SLOPE_START_X = 38.1
CUT_SLOPE_END_X = 57.93

plate = s3d.box("Plate", WIDTH, HEIGHT, PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=(HOLE_CENTER_X - WIDTH / 2, HOLE_CENTER_Y - HEIGHT / 2))
cut_profile = s3d.poly([
    (WIDTH / 2, LOWER_CUT_HEIGHT - HEIGHT / 2),
    (CUT_SLOPE_END_X - WIDTH / 2, LOWER_CUT_HEIGHT - HEIGHT / 2),
    (CUT_SLOPE_START_X - WIDTH / 2, CUT_TOP_HEIGHT - HEIGHT / 2),
    (WIDTH / 2, CUT_TOP_HEIGHT - HEIGHT / 2),
])
cut_tool = s3d.extrude("Sloped cut", cut_profile, PLATE_THICKNESS * 3)
cut_tool = s3d.at(cut_tool, z=-PLATE_THICKNESS)
s3d.cut(plate, cut_tool)