import sand3d as s3d

PLATE_WIDTH = 50.8
PLATE_HEIGHT = 50.8
PLATE_THICKNESS = 2.9718
PLATE_X_MIN = -25.98
PLATE_X_MAX = 24.82
PLATE_Y_MIN = -25.69
PLATE_Y_MAX = 25.11
PLATE_Z_MIN = 25.4
NOTCH_Y_BOTTOM = 15.11
NOTCH_Y_TOP = PLATE_Y_MAX + 1
NOTCH_INNER_X = 7.58
NOTCH_OUTER_X = 12.66
NOTCH_WIDE_INNER_X = 6.84
NOTCH_WIDE_OUTER_X = 13.45
NOTCH_WIDE_Y_MIN = 17.47
NOTCH_WIDE_Y_MAX = 20.01
TAB_LEFT_INNER = -12.66
TAB_LEFT_OUTER = -7.93
TAB_RIGHT_INNER = 7.81
TAB_RIGHT_OUTER = 12.21
RELIEF_Y = -21.09
LEFT_HOLE_DIAMETER = 2 * 1.47
RIGHT_HOLE_DIAMETER = 2 * 1.4732
LEFT_HOLE_X = -10.08
RIGHT_HOLE_X = 10.31
HOLE_Y = -23.31

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)

def cut_rectangle(ob, x1, x2, y1, y2):
    tool = s3d.box("Rectangular cutter", x2 - x1, y2 - y1, PLATE_THICKNESS + 2)
    tool = s3d.at(tool, x=(x1 + x2) / 2, y=(y1 + y2) / 2, z=-1)
    s3d.cut(ob, tool)

x_shift = (PLATE_X_MIN + PLATE_X_MAX) / 2
y_shift = (PLATE_Y_MIN + PLATE_Y_MAX) / 2
for side in (-1, 1):
    x1 = side * NOTCH_INNER_X - x_shift
    x2 = side * NOTCH_OUTER_X - x_shift
    cut_rectangle(plate, min(x1, x2), max(x1, x2), NOTCH_Y_BOTTOM - y_shift, NOTCH_Y_TOP - y_shift)
    x1 = side * NOTCH_WIDE_INNER_X - x_shift
    x2 = side * NOTCH_WIDE_OUTER_X - x_shift
    cut_rectangle(plate, min(x1, x2), max(x1, x2), NOTCH_WIDE_Y_MIN - y_shift, NOTCH_WIDE_Y_MAX - y_shift)

cut_rectangle(plate, PLATE_X_MIN - 1 - x_shift, TAB_LEFT_INNER - x_shift, PLATE_Y_MIN - 1 - y_shift, RELIEF_Y - y_shift)
cut_rectangle(plate, TAB_LEFT_OUTER - x_shift, TAB_RIGHT_INNER - x_shift, PLATE_Y_MIN - 1 - y_shift, RELIEF_Y - y_shift)
cut_rectangle(plate, TAB_RIGHT_OUTER - x_shift, PLATE_X_MAX + 1 - x_shift, PLATE_Y_MIN - 1 - y_shift, RELIEF_Y - y_shift)

s3d.hole(plate, LEFT_HOLE_DIAMETER, on=(LEFT_HOLE_X - x_shift, HOLE_Y - y_shift))
s3d.hole(plate, RIGHT_HOLE_DIAMETER, on=(RIGHT_HOLE_X - x_shift, HOLE_Y - y_shift))