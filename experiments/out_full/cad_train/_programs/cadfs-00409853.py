import sand3d as s3d

LENGTH = 89
WIDTH = 18
EXTRUSION_DEPTH = 18
FILLET_RADIUS = 5
FILLET_SEGMENTS = 8

part = s3d.extrude("Part", s3d.rect(LENGTH, WIDTH), EXTRUSION_DEPTH)
part = s3d.transform(part, x=LENGTH / 2)
s3d.fillet(part, FILLET_RADIUS, edges="side")