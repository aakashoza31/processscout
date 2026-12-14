import sand3d as s3d

WIDTH = 80
DEPTH = 80
HEIGHT = 30
WALL = 2

outline = s3d.poly([(-WIDTH / 2, -DEPTH / 2), (WIDTH / 2, -DEPTH / 2), (WIDTH / 2, DEPTH / 2), (WIDTH / 2 - WALL, DEPTH / 2), (WIDTH / 2 - WALL, -DEPTH / 2 + WALL), (-WIDTH / 2, -DEPTH / 2 + WALL)])
part = s3d.extrude("angle", outline, HEIGHT)
s3d.chamfer(part, 0.5, edges="all")