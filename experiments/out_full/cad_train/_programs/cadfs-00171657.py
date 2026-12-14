import sand3d as s3d

OUTER_SIDE = 152.4
WALL_THICKNESS = 6.35
LENGTH = 304.8
HOLE_DIAMETER = 12.7

tube = s3d.extrude("SquareTube", s3d.rect(OUTER_SIDE, OUTER_SIDE), LENGTH)
s3d.shell(tube, WALL_THICKNESS, open="top bottom")
s3d.hole(tube, HOLE_DIAMETER, on=s3d.Frame((0, OUTER_SIDE / 2, LENGTH / 2), normal=(0, 1, 0), up=(0, 0, 1)), depth=WALL_THICKNESS)
tube = s3d.transform(tube, x=-LENGTH / 2, ry=90)