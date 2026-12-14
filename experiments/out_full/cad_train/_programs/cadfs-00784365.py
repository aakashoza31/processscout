import sand3d as s3d

WIDTH = 76.2
HEIGHT = 50.8
DEPTH = 152.4
CHAMFER = 5.08

part = s3d.extrude("Part", s3d.poly([(-WIDTH / 2 + CHAMFER, -HEIGHT / 2), (WIDTH / 2 - CHAMFER, -HEIGHT / 2), (WIDTH / 2, -HEIGHT / 2 + CHAMFER), (WIDTH / 2, HEIGHT / 2), (-WIDTH / 2 + CHAMFER, HEIGHT / 2), (-WIDTH / 2, HEIGHT / 2 - CHAMFER), (-WIDTH / 2, -HEIGHT / 2 + CHAMFER)]), DEPTH)