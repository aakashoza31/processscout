import sand3d as s3d

WIDTH = 10.0
DEPTH = 15.0
HEIGHT = 6.0
NOTCH_WIDTH = 3.0
NOTCH_DEPTH_FROM_TOP = 3.0
HOLE_CENTER_X = 6.5
HOLE_DIAMETER = 4.0
MARGIN = max(WIDTH, DEPTH, HEIGHT)

part = s3d.extrude("Part", s3d.rect(WIDTH, DEPTH), HEIGHT)
notch = s3d.at(s3d.box("notch", NOTCH_WIDTH + MARGIN, DEPTH + 2 * MARGIN, HEIGHT + MARGIN - (HEIGHT - NOTCH_DEPTH_FROM_TOP)), x=-(WIDTH + MARGIN) / 2, z=HEIGHT - NOTCH_DEPTH_FROM_TOP)
s3d.cut(part, notch)
s3d.hole(part, HOLE_DIAMETER, on=(HOLE_CENTER_X - WIDTH / 2, 0), depth=25.0)
