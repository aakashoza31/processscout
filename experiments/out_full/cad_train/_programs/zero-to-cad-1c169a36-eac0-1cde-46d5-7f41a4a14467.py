import sand3d as s3d

WIDTH = 10
DEPTH = 10
HEIGHT = 5

profile = s3d.poly([(0, 0), (WIDTH, 0), (WIDTH, HEIGHT), (WIDTH / 2, DEPTH), (0, HEIGHT)])
part = s3d.extrude("ExtrudedProfile", profile, HEIGHT)
s3d.at(part, x=-WIDTH / 2, y=-DEPTH / 2)