import sand3d as s3d

LENGTH = 76.2
SIDE = 9.525
CHAMFER_WIDTH = 0.254
HOLE_DIAMETER = 1.5875
HOLE_OFFSET_FROM_END = 12.7

bar = s3d.extrude("ChamferedBar", s3d.rect(SIDE, SIDE, chamfer=CHAMFER_WIDTH), LENGTH)
bar = s3d.at(bar, x=-LENGTH / 2, z=SIDE / 2, ry=90)
s3d.hole(bar, HOLE_DIAMETER, on=(-LENGTH / 2 + HOLE_OFFSET_FROM_END, 0))