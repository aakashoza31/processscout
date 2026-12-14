import sand3d as s3d

FLANGE_RADIUS = 12.5
SHAFT_RADIUS = 10.0
BORE_RADIUS = 4.51
FLANGE_DEPTH = 28.0162
SHAFT_DEPTH = 150.0
NOTCH_INNER_X = 10.9855
NOTCH_OUTER_X = 21.89
NOTCH_HEIGHT = 9.652
NOTCH_DEPTH = 25.4
CHAMFER_WIDTH = 1.524

flange = s3d.at(s3d.cylinder("flange", 2 * FLANGE_RADIUS, FLANGE_DEPTH), z=SHAFT_DEPTH)
shaft = s3d.cylinder("shaft", 2 * SHAFT_RADIUS, SHAFT_DEPTH)
s3d.hole(flange, 2 * BORE_RADIUS, depth=FLANGE_DEPTH)
notch_width = NOTCH_OUTER_X - NOTCH_INNER_X
notch = s3d.box("relief", notch_width, NOTCH_DEPTH, NOTCH_HEIGHT)
notch_x = (NOTCH_INNER_X + NOTCH_OUTER_X) / 2
notches = s3d.at(notch, on=[s3d.Frame((notch_x, 0, SHAFT_DEPTH)), s3d.Frame((-notch_x, 0, SHAFT_DEPTH))])
s3d.cut(flange, notches)
s3d.chamfer(flange, CHAMFER_WIDTH, angle=35)
