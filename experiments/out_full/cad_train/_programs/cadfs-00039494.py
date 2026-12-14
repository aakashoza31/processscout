import sand3d as s3d

WIDTH = 127.66
LENGTH = 115.07
DEPTH = 25.4
FILLET_RADIUS = 5.08
HOLE_DIAMETER = 6.35

part = s3d.extrude("Part", s3d.rect(WIDTH, LENGTH), DEPTH)
s3d.fillet(part, FILLET_RADIUS, edges="top")
s3d.hole(part, HOLE_DIAMETER)
