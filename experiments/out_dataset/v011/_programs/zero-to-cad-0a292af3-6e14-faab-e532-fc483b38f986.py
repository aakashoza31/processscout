import sand3d as s3d
VERTICAL_LEG_LENGTH = 80.0
HORIZONTAL_LEG_LENGTH = 60.0
LEG_WIDTH = 20.0
THICKNESS = 10.0
SPLIT_CUT_WIDTH = 4.0
CENTRAL_HOLE_DIAMETER = 12.0
HORIZONTAL_HOLE_DIAMETER = 6.0
HORIZONTAL_HOLE_SPACING = 20.0
CHAMFER_DISTANCE = 1.0

profile = s3d.poly([(-30, -40), (30, -40), (30, -20), (-10, -20), (-10, 40), (-30, 40)])
bracket = s3d.extrude("L bracket", profile, THICKNESS)
s3d.chamfer(bracket, CHAMFER_DISTANCE, angle=1)
split = s3d.at(s3d.box("split tool", SPLIT_CUT_WIDTH, VERTICAL_LEG_LENGTH - LEG_WIDTH, THICKNESS + 2 * CHAMFER_DISTANCE), x=-30, y=0, z=THICKNESS/2)
s3d.cut(bracket, split)
s3d.hole(bracket, CENTRAL_HOLE_DIAMETER, on=s3d.Frame((-20, 10, 0)))
s3d.hole(bracket, HORIZONTAL_HOLE_DIAMETER, on=[s3d.Frame((10, -30, 0)), s3d.Frame((30, -30, 0))])