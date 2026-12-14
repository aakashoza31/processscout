import sand3d as s3d

WIDTH = 80
DEPTH = 70
HEIGHT = 20
LEG = 20
BEVEL = 4
HOLE_D = 5.5
HOLE_DEPTH = 3

body = s3d.extrude("body", s3d.poly([(-WIDTH / 2, -DEPTH / 2), (WIDTH / 2, -DEPTH / 2), (WIDTH / 2, -DEPTH / 2 + LEG), (-WIDTH / 2 + LEG, -DEPTH / 2 + LEG), (-WIDTH / 2 + LEG, DEPTH / 2), (-WIDTH / 2, DEPTH / 2)]), HEIGHT)
s3d.chamfer(body, BEVEL, edges="all")
s3d.hole(body, HOLE_D, on=(0, -DEPTH / 2 + LEG / 2), depth=HOLE_DEPTH)
