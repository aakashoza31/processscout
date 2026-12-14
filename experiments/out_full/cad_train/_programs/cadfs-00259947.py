import sand3d as s3d

WIDTH = 13.5
HEIGHT = 7.8
DEPTH = 8.0

part = s3d.box("Part", WIDTH, HEIGHT, DEPTH)
s3d.hole(part, 0.8, on=[(-4.75, 1.9), (-3.05, 1.9), (-3.05, -1.9), (4.75, 1.27), (4.75, -1.27)])