import sand3d as s3d

WIDTH = 15
HEIGHT = 26
DEPTH = 22.5298
FRONT_HOLE_DIAMETER = 4.2
FRONT_HOLE_Z = 10
SIDE_HOLE_DIAMETER = 5.5
SIDE_HOLE_Z = 10

body = s3d.box("Body", WIDTH, HEIGHT, DEPTH)
s3d.hole(body, FRONT_HOLE_DIAMETER, on=s3d.Frame((0, 0, FRONT_HOLE_Z), normal=(0, 1, 0)))
s3d.hole(body, SIDE_HOLE_DIAMETER, on=s3d.Frame((0, 0, SIDE_HOLE_Z), normal=(1, 0, 0)))