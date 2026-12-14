import sand3d as s3d
WIDTH = 30
LENGTH = 30
HEIGHT = 10
HOLE_DIAMETER = 4
HOLE_DEPTH = 6
CORNER_RADIUS = 3
part = s3d.extrude("Part", s3d.rect(WIDTH, LENGTH, chamfer=CORNER_RADIUS), HEIGHT)
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=part.face("top"))