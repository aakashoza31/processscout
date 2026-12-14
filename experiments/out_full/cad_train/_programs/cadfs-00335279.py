import sand3d as s3d

TOP_Y = 45.11
RIGHT_INNER_X = 21.29
RIGHT_OUTER_X = 49.62
RIGHT_MID_X = 21.11
RIGHT_LOWER_X = 36.63
BOTTOM_Y = -29.95
LEFT_LOWER_X = -24.18
LEFT_MID_X = -12.63
LEFT_OUTER_X = -38.98
LEFT_INNER_X = -18.59
RIGHT_MID_Y = -22.74
RIGHT_LOWER_Y = -51.97
LEFT_LOWER_Y = -51.43
LEFT_MID_Y = -22.19
EXTRUDE_DEPTH = 76.2

# Outline vertices are the source sketch translated by half its x and y bounds, rounded to 0.01 mm.
profile = [
    (-5.32, 48.54),
    (15.97, 3.43),
    (44.30, 3.43),
    (15.79, -19.31),
    (31.31, -48.54),
    (-5.32, -26.53),
    (-29.50, -48.00),
    (-17.95, -18.77),
    (-44.30, 3.43),
    (-23.91, 3.43),
]
s3d.extrude("ExtrudedProfile", s3d.poly(profile), EXTRUDE_DEPTH)