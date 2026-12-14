import sand3d as s3d

DIAMETER = 49.98
HEIGHT = 30
NOTCH_DIAMETER = 22.5
CENTER_HOLE = 4

body = s3d.cylinder("body", DIAMETER, HEIGHT)
notch = s3d.at(s3d.cylinder("notch_tool", NOTCH_DIAMETER, HEIGHT), x=-DIAMETER / 2)
s3d.cut(body, notch)
s3d.hole(body, CENTER_HOLE)
s3d.chamfer(body, 0.4, edges="all")