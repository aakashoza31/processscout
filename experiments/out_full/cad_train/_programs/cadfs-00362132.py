import sand3d as s3d

WIDTH = 25.0
HEIGHT = 25.0
DEPTH = 25.0
WALL = 2.4

solid = s3d.extrude("L_shaped_solid", s3d.poly([(-WIDTH / 2, -HEIGHT / 2), (WIDTH / 2, -HEIGHT / 2), (WIDTH / 2, -HEIGHT / 2 + WALL), (-WIDTH / 2 + WALL, -HEIGHT / 2 + WALL), (-WIDTH / 2 + WALL, HEIGHT / 2), (-WIDTH / 2, HEIGHT / 2)]), DEPTH)