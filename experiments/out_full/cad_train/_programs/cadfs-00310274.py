import sand3d as s3d

LENGTH = 60
WIDTH = 40
DEPTH = 30
CHAMFER = 10
HOLE_DIAMETER = 9
HOLE_SPACING_FROM_END = 15
HOLE_COUNT = 2

section = s3d.poly([(0, 10), (0, WIDTH), (-DEPTH, WIDTH), (-DEPTH, 10), (-(DEPTH-CHAMFER), 0), (-CHAMFER, 0)])
part = s3d.extrude("Part", section, LENGTH)
part = s3d.at(part, ry=90, x=-LENGTH/2, y=-WIDTH/2)
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, LENGTH-2*HOLE_SPACING_FROM_END))