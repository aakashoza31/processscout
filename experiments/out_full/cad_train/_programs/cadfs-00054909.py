import sand3d as s3d

X_MIN = -60.45
X_MAX = 53.85
Y_MIN = -96.69
Y_MAX = 182.71
PLATE_THICKNESS = 5.842
RECESS_DEPTH = PLATE_THICKNESS
RECESS_WIDTH = 25.4
CUT_MARGIN = 1.0

plate = s3d.box("Plate", X_MAX - X_MIN, Y_MAX - Y_MIN, PLATE_THICKNESS)
# Recess intervals are the source sketch positions, rounded here to 0.01 mm.
end_recess_x = [(-47.75, -22.35), (15.75, 41.15)]
end_recess_y = [(Y_MIN, Y_MIN + RECESS_DEPTH), (Y_MAX - RECESS_DEPTH, Y_MAX)]
side_recess_y = [(-71.29, -45.89), (-20.49, 4.91), (30.31, 55.71), (81.11, 106.51), (131.91, 157.31)]
left_recess_x = (X_MIN, X_MIN + RECESS_DEPTH)
right_recess_x = (X_MAX - RECESS_DEPTH, X_MAX)
cutters = []
for xa, xb in end_recess_x:
    for ya, yb in end_recess_y:
        cutters.append(s3d.at(s3d.box("end recess", xb - xa, yb - ya, PLATE_THICKNESS + 2 * CUT_MARGIN), x=(xa + xb) / 2 - (X_MIN + X_MAX) / 2, y=(ya + yb) / 2 - (Y_MIN + Y_MAX) / 2, z=-CUT_MARGIN))
for ya, yb in side_recess_y:
    for xa, xb in (left_recess_x, right_recess_x):
        cutters.append(s3d.at(s3d.box("side recess", xb - xa, yb - ya, PLATE_THICKNESS + 2 * CUT_MARGIN), x=(xa + xb) / 2 - (X_MIN + X_MAX) / 2, y=(ya + yb) / 2 - (Y_MIN + Y_MAX) / 2, z=-CUT_MARGIN))
s3d.cut(plate, cutters)