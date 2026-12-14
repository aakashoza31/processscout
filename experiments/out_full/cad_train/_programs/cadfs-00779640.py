import sand3d as s3d

HALF_WIDTH = 74
BOTTOM_Y = -62.5
TOP_Y = 62.5
SHOULDER_Y = 52.5
NOTCH_X = 10
THICKNESS = 0.9
FILLET_RADIUS = 5

plate = s3d.extrude("ParametricPlate", s3d.poly([(HALF_WIDTH, BOTTOM_Y), (-HALF_WIDTH, BOTTOM_Y), (-HALF_WIDTH, TOP_Y), (0, TOP_Y), (NOTCH_X, SHOULDER_Y), (HALF_WIDTH, SHOULDER_Y)]), THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="side")