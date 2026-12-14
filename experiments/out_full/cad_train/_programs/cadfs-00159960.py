import sand3d as s3d

WIDTH = 800
HEIGHT = 1000
DEPTH = 15

shape = s3d.extrude("L_extrusion", s3d.poly([(-WIDTH / 2, HEIGHT / 2), (WIDTH / 2, HEIGHT / 2), (WIDTH / 2, (HEIGHT / 2) - 415), ((WIDTH / 2) - 200, (HEIGHT / 2) - 415), ((WIDTH / 2) - 200, -HEIGHT / 2), (-WIDTH / 2, -HEIGHT / 2)]), DEPTH)