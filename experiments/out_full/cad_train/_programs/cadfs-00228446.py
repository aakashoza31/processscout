import sand3d as s3d

LENGTH = 25.0
WIDTH = 10.0
DEPTH = 8.0

body = s3d.box("ParametricBody", LENGTH, WIDTH, DEPTH)
s3d.hole(body, 4.9, on=(-7.5, 0))
s3d.hole(body, 5.0, on=(0, 0))
s3d.hole(body, 5.1, on=(7.5, 0))