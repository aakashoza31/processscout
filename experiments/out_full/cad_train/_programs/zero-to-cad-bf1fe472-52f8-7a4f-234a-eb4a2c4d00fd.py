import sand3d as s3d

WIDTH = 80
DEPTH = 60
HEIGHT = 30
THICKNESS = 8
BEVEL = 1

outline = s3d.poly([(-WIDTH / 2, -DEPTH / 2), (-WIDTH / 2 + THICKNESS, -DEPTH / 2), (-WIDTH / 2 + THICKNESS, DEPTH / 2 - THICKNESS), (WIDTH / 2, DEPTH / 2 - THICKNESS), (WIDTH / 2, DEPTH / 2), (-WIDTH / 2, DEPTH / 2)])
part = s3d.extrude("L bracket", outline, HEIGHT)
s3d.chamfer(part, BEVEL)