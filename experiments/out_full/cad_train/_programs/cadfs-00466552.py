import sand3d as s3d

LEFT_X = -10.0
STEP_X = 0.0
MIDDLE_X = 16.0
RIGHT_X = 21.0
BOTTOM_Y = 0.0
TOP_Y = 60.0
MIDDLE_BOTTOM_Y = 50.0
RIGHT_BOTTOM_Y = 45.0
EXTRUSION_DEPTH = 50.0
HOLE_CENTER_Y = 27.0
HOLE_CENTER_Z = 0.0
HOLE_RADIUS = 17.0

body = s3d.extrude("ParametricPart", s3d.poly([
    (LEFT_X - 5.5, BOTTOM_Y - 30.0),
    (STEP_X - 5.5, BOTTOM_Y - 30.0),
    (STEP_X - 5.5, MIDDLE_BOTTOM_Y - 30.0),
    (MIDDLE_X - 5.5, MIDDLE_BOTTOM_Y - 30.0),
    (MIDDLE_X - 5.5, RIGHT_BOTTOM_Y - 30.0),
    (RIGHT_X - 5.5, RIGHT_BOTTOM_Y - 30.0),
    (RIGHT_X - 5.5, TOP_Y - 30.0),
    (LEFT_X - 5.5, TOP_Y - 30.0),
]), EXTRUSION_DEPTH)
s3d.hole(body, HOLE_RADIUS * 2, on=s3d.Frame((LEFT_X - 5.5, HOLE_CENTER_Y - 30.0, HOLE_CENTER_Z + EXTRUSION_DEPTH / 2), normal=(1, 0, 0), up=(0, 1, 0)), depth=STEP_X - LEFT_X)