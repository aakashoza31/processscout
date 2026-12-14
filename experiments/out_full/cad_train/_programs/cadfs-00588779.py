import sand3d as s3d

DIAGONAL_X = 29.79
DIAGONAL_Y = 28.62
LENGTH_X = 59.97
OFFSET_DISTANCE = 25.4
DEPTH = 25.4

outline = [
    (0, 0),
    (-DIAGONAL_X, DIAGONAL_Y),
    (-LENGTH_X, DIAGONAL_Y),
    (-LENGTH_X, 0),
]
part = s3d.extrude("ExtrudedSketch", s3d.poly(outline), DEPTH)
s3d.at(part, x=LENGTH_X / 2, y=-DIAGONAL_Y / 2, z=OFFSET_DISTANCE)