import sand3d as s3d

WIDTH = 300
HEIGHT = 200
DEPTH = 100
HOLE_DIAMETER = 30
HOLE_X = 115.39 - ((-142.76 + 157.24) / 2)

plate = s3d.extrude("Part", s3d.rect(WIDTH, HEIGHT), DEPTH)
s3d.hole(plate, HOLE_DIAMETER, on=(HOLE_X, 0))