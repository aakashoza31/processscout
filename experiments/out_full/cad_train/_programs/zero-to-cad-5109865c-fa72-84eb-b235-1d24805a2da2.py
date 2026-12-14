import sand3d as s3d

LENGTH = 80
WIDTH = 30
THICKNESS = 6
FILLET_RADIUS = 2
FILLET_SEGMENTS = 12

part = s3d.extrude("Part", s3d.rect(LENGTH, WIDTH), THICKNESS)
s3d.fillet(part, FILLET_RADIUS, edges="top bottom")
