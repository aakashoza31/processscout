import sand3d as s3d

WIDTH = 2.0 * 142.875
HEIGHT = 2.0 * 155.575
DEPTH = 469.9
OFFSET = 25.4

body = s3d.box("BenchGrinder", WIDTH, HEIGHT, DEPTH)
s3d.at(body, z=OFFSET)