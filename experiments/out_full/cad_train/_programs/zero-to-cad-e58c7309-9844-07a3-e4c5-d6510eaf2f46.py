import sand3d as s3d

DIAMETER = 59.98
HEIGHT = 60
WALL = 1.5

outer = s3d.cylinder("outer", DIAMETER, HEIGHT)
inner = s3d.cylinder("inner", DIAMETER - 2 * WALL, HEIGHT)
wall = s3d.cut(outer, inner)
clip = s3d.at(s3d.box("clip", DIAMETER, DIAMETER / 2, HEIGHT), y=DIAMETER / 4)
s3d.intersect(wall, clip)
