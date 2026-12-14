import sand3d as s3d

DEPTH = 123.44
OUTER_RADIUS = 43.59
# Sketch vertices, translated by the outline bounding-box centre (-0.2129074, -3.9019706), rounded to 0.01 mm.
BAR = [(-67.73, -49.11), (67.73, -49.11), (67.73, -69.38), (-67.73, -69.38)]
LEFT_EXTENSION = [(-6.82, 40.09), (-18.57, 69.38), (-58.64, -2.61), (-44.30, -18.59), (-41.84, -14.40)]
RIGHT_EXTENSION = [(18.46, 36.65), (48.30, 62.90), (64.17, -18.24), (45.27, -18.24), (42.82, -12.10)]

part = s3d.at(s3d.cylinder("Part", OUTER_RADIUS * 2, DEPTH), x=0.0, y=-2.93)
bar = s3d.extrude("LowerBar", s3d.poly(BAR), DEPTH)
left = s3d.extrude("LeftExtension", s3d.poly(LEFT_EXTENSION), DEPTH)
right = s3d.extrude("RightExtension", s3d.poly(RIGHT_EXTENSION), DEPTH)
s3d.join(part, bar, left, right)
s3d.hole(part, 25.45, on=(-11.27, 14.16))
s3d.hole(part, 23.83, on=(15.97, 13.84))
s3d.hole(part, 7.63, on=(0.21, -9.12))