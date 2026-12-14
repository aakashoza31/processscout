import sand3d as s3d

MAIN_RADIUS = 12.7
INNER_RADIUS = 9.525
MAIN_LENGTH = 127.0
END_LENGTH = 12.7
OFFSET = 25.4
SQUARE_SIDE = 10.16

body = s3d.extrude("barrel", s3d.circle(2 * MAIN_RADIUS), MAIN_LENGTH, on=s3d.Frame((-63.5, 0, 12.7), normal=(1, 0, 0), up=(0, 0, 1)))
left_end = s3d.extrude("left end", s3d.circle(2 * INNER_RADIUS), END_LENGTH, on=s3d.Frame((-76.2, 0, 12.7), normal=(1, 0, 0), up=(0, 0, 1)))
right_end = s3d.extrude("right end", s3d.circle(2 * INNER_RADIUS), END_LENGTH, on=s3d.Frame((63.5, 0, 12.7), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.join(body, left_end)
square = s3d.at(s3d.box("square shoulder", END_LENGTH, SQUARE_SIDE, SQUARE_SIDE), x=-69.85, z=7.62)
s3d.join(body, square)
# Longitudinal relief cross-section in the source sketch's Y/Z coordinates, rounded to 0.01 mm.
RELIEF_PROFILE = [(0, 0), (12.7, 0), (9.48, -2.04), (9.76, -2.47), (14.76, 0.71), (14.49, 1.14)]
relief = s3d.extrude("longitudinal relief", s3d.poly(RELIEF_PROFILE), 266.7, on=s3d.Frame((-190.5, 0, 12.7), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.cut(body, relief)