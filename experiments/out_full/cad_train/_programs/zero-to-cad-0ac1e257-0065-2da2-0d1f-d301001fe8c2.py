import sand3d as s3d

WIDTH = 10
DEPTH = 7
EXTRUSION_HEIGHT = 5

profile = s3d.poly([(0, 0), (WIDTH, 0), (WIDTH, 5), (5, DEPTH), (0, 5)])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_HEIGHT)
s3d.at(part, x=-WIDTH / 2, y=-DEPTH / 2)