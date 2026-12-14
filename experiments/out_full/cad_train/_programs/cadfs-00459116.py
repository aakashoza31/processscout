import sand3d as s3d

LENGTH = 150.0
HEIGHT = 15.0
DEPTH = 25.0
FILLET_RADIUS = 5.0

part = s3d.extrude("ExtrudedFilletedPart", s3d.rect(LENGTH, DEPTH), HEIGHT)
s3d.fillet(part, FILLET_RADIUS, edges="side")
s3d