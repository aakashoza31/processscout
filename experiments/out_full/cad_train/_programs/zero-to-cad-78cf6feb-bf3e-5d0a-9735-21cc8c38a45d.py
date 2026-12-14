import sand3d as s3d

WIDTH = 80
DEPTH = 60
HEIGHT = 20
WALL = 7

body = s3d.extrude("body", s3d.poly([(-WIDTH / 2, -DEPTH / 2), (WIDTH / 2, -DEPTH / 2), (WIDTH / 2, -DEPTH / 2 + WALL), (-WIDTH / 2 + WALL, -DEPTH / 2 + WALL), (-WIDTH / 2 + WALL, DEPTH / 2), (-WIDTH / 2, DEPTH / 2)]), HEIGHT)