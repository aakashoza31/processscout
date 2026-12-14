import sand3d as s3d

LENGTH = 108.77
HEIGHT = 54.63
DEPTH = 25.4
FILLET_RADIUS = 5.0

part = s3d.box("Part", LENGTH, HEIGHT, DEPTH)
part = s3d.fillet(part, FILLET_RADIUS, edges="bottom")