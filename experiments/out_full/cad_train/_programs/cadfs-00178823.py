import sand3d as s3d

WIDTH = 139.7
HEIGHT = 38.1
LENGTH = 914.4
CHAMFER = 13.87
RIGHT_BOTTOM = WIDTH - CHAMFER

prism = s3d.extrude("ChamferedPrism", s3d.poly([(CHAMFER, 0), (RIGHT_BOTTOM, 0), (WIDTH, HEIGHT), (0, HEIGHT)]), LENGTH)
s3d.at(prism, x=-WIDTH / 2, y=-HEIGHT / 2)
