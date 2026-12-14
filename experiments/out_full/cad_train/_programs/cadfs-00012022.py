import sand3d as s3d

OUTER_HALF_X = 190.5
OUTER_HALF_Y = 127.0
INNER_HALF_X = 180.18
INNER_TOP_Y = 116.68
INNER_BOTTOM_Y = -92.87
EXTRUSION_DEPTH = 6.35

frame = s3d.extrude("RectangularFrame", s3d.poly([
    (-OUTER_HALF_X, OUTER_HALF_Y),
    (OUTER_HALF_X, OUTER_HALF_Y),
    (OUTER_HALF_X, -OUTER_HALF_Y),
    (-OUTER_HALF_X, -OUTER_HALF_Y),
    (-OUTER_HALF_X, OUTER_HALF_Y),
],), EXTRUSION_DEPTH)
opening = s3d.extrude("opening", s3d.poly([
    (-INNER_HALF_X, INNER_TOP_Y),
    (INNER_HALF_X, INNER_TOP_Y),
    (INNER_HALF_X, INNER_BOTTOM_Y),
    (-INNER_HALF_X, INNER_BOTTOM_Y),
]), EXTRUSION_DEPTH)
s3d.cut(frame, opening)