import sand3d as s3d

WIDTH = 171.59
HEIGHT = 90.33
DEPTH = 50.8
CHAMFER = 5.08

solid = s3d.extrude("ChamferedSolid", s3d.poly([(-WIDTH / 2 + CHAMFER, HEIGHT / 2), (WIDTH / 2 - CHAMFER, HEIGHT / 2), (WIDTH / 2, HEIGHT / 2 - CHAMFER), (WIDTH / 2, -HEIGHT / 2 + CHAMFER), (WIDTH / 2 - CHAMFER, -HEIGHT / 2), (-WIDTH / 2, -HEIGHT / 2), (-WIDTH / 2, HEIGHT / 2 - CHAMFER)]), DEPTH)