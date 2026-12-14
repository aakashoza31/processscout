import sand3d as s3d

WIDTH = 60
DEPTH = 30
HEIGHT = 80
WALL = 4
BEVEL = 1

angle = s3d.extrude("angle", s3d.poly([(-WIDTH / 2, -DEPTH / 2), (-WIDTH / 2 + WALL, -DEPTH / 2), (-WIDTH / 2 + WALL, DEPTH / 2 - WALL), (WIDTH / 2, DEPTH / 2 - WALL), (WIDTH / 2, DEPTH / 2), (-WIDTH / 2, DEPTH / 2)]), HEIGHT)
s3d.chamfer(angle, BEVEL, edges="all")