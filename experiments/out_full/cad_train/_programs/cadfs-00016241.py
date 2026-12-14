import sand3d as s3d

WIDTH = 1800.0
HEIGHT = 80.0
DEPTH = 26.0
CORNER_CUT = 25.0

part = s3d.extrude("ParametricSolid", s3d.poly([(-WIDTH / 2, HEIGHT / 2), (WIDTH / 2, HEIGHT / 2), (WIDTH / 2, -HEIGHT / 2 + CORNER_CUT), (WIDTH / 2 - CORNER_CUT, -HEIGHT / 2), (-WIDTH / 2 + CORNER_CUT, -HEIGHT / 2), (-WIDTH / 2, -HEIGHT / 2 + CORNER_CUT)]), DEPTH)