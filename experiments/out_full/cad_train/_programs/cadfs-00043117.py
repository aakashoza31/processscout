import sand3d as s3d

WIDTH = 167.08
HEIGHT = 129.64
DEPTH = 76.2
CHAMFER_WIDTH = 12.7

part = s3d.extrude("ChamferedBlock", s3d.poly([(-WIDTH / 2 + CHAMFER_WIDTH, -HEIGHT / 2), (WIDTH / 2, -HEIGHT / 2), (WIDTH / 2, HEIGHT / 2), (-WIDTH / 2, HEIGHT / 2), (-WIDTH / 2, -HEIGHT / 2 + CHAMFER_WIDTH)]), DEPTH)