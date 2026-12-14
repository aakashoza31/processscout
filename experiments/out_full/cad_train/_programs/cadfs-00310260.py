import sand3d as s3d
LENGTH = 55.0
HEIGHT = 40.0
DEPTH = 50.1
LARGE_CHAMFER = 20.0
SMALL_CHAMFER = 1.0
HOLE_DIAMETER = 4.2
HOLE_PITCH = 25.0
HOLE_Y = -10.0

part = s3d.extrude("Part", s3d.poly([(-HEIGHT / 2, 0), (HEIGHT / 2, 0), (HEIGHT / 2, DEPTH - SMALL_CHAMFER), (HEIGHT / 2 - SMALL_CHAMFER, DEPTH), (LARGE_CHAMFER - HEIGHT / 2, DEPTH), (-HEIGHT / 2, DEPTH - LARGE_CHAMFER)]), LENGTH)
part = s3d.at(part, x=-LENGTH / 2, rx=90, rz=90)
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_PITCH).move(y=HOLE_Y))