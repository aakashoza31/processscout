import sand3d as s3d

WIDTH = 20
DEPTH = 60
HEIGHT = 80
THICKNESS = 8
BEVEL = 1

outline = s3d.poly([(-WIDTH / 2, -DEPTH / 2), (-WIDTH / 2 + THICKNESS, -DEPTH / 2), (-WIDTH / 2 + THICKNESS, DEPTH / 2 - THICKNESS), (WIDTH / 2, DEPTH / 2 - THICKNESS), (WIDTH / 2, DEPTH / 2), (-WIDTH / 2, DEPTH / 2)])
body = s3d.extrude("body", outline, HEIGHT)
s3d.chamfer(body, BEVEL, edges="all")