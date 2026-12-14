import sand3d as s3d

INNER_WIDTH = 20.0
INNER_HEIGHT = 10.0
UPPER_EXTENSION = 2.0
LOWER_EXTENSION = 4.0
LEFT_EXTENSION = 3.0
RIGHT_EXTENSION = 5.0
DEPTH = 5.0

profile = s3d.poly([(5, 10), (5, 0), (0, -4), (-20, -4), (-23, 0), (-23, 10), (-20, 12), (0, 12)])
opening = s3d.poly([(0, 10), (0, 0), (-20, 0), (-20, 10)])
part = s3d.extrude("profile", profile, DEPTH)
part = s3d.cut(part, s3d.extrude("opening", opening, DEPTH))
part = s3d.transform(part, x=9, y=-1, z=0)