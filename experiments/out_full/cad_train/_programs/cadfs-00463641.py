import sand3d as s3d

EXTRUSION_DEPTH = 127.0
X_INNER = 12.7
X_STEP = 44.45
X_SLOPE = 67.31
X_OUTER = 88.9
Y_TOP = 76.2
Y_TOP_STEP = 63.5
Y_HOLE_TOP = 33.26
Y_HOLE_BOTTOM = -4.84
Y_BOTTOM_STEP = -25.4
Y_BOTTOM = -38.1
Y_SLOPE_POINT = 19.05
HOLE_WIDTH_OUTER = 66.675

profile = s3d.poly([
    (-X_OUTER, Y_SLOPE_POINT), (-X_SLOPE, Y_TOP), (-X_STEP, Y_TOP),
    (-X_STEP, Y_TOP_STEP), (-X_INNER, Y_TOP_STEP), (-X_INNER, Y_TOP),
    (0, Y_TOP), (X_INNER, Y_TOP), (X_INNER, Y_TOP_STEP),
    (X_STEP, Y_TOP_STEP), (X_STEP, Y_TOP), (X_SLOPE, Y_TOP),
    (X_OUTER, Y_SLOPE_POINT), (X_SLOPE, Y_BOTTOM), (X_STEP, Y_BOTTOM),
    (X_STEP, Y_BOTTOM_STEP), (X_INNER, Y_BOTTOM_STEP), (X_INNER, Y_BOTTOM),
    (0, Y_BOTTOM), (-X_INNER, Y_BOTTOM), (-X_INNER, Y_BOTTOM_STEP),
    (-X_STEP, Y_BOTTOM_STEP), (-X_STEP, Y_BOTTOM), (-X_SLOPE, Y_BOTTOM),
])
part = s3d.extrude("profile", profile, EXTRUSION_DEPTH)
opening_width = HOLE_WIDTH_OUTER - X_INNER
opening_height = Y_HOLE_TOP - Y_HOLE_BOTTOM
opening_y = (Y_HOLE_TOP + Y_HOLE_BOTTOM) / 2
opening_offset = (HOLE_WIDTH_OUTER + X_INNER) / 2
cutters = s3d.at(s3d.box("opening", opening_width, opening_height, EXTRUSION_DEPTH), x=opening_offset, y=opening_y)
other_opening = s3d.at(s3d.copy(s3d.box("opening_copy", opening_width, opening_height, EXTRUSION_DEPTH)), x=-opening_offset, y=opening_y)
s3d.cut(part, cutters, other_opening)