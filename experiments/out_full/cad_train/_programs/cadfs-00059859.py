import sand3d as s3d

WIDTH = 52.0
HEIGHT = 37.0
DEPTH = 12.0
FILLET_RADIUS = 6.0

part = s3d.box("ExtrudedAndFilletedPart", WIDTH, HEIGHT, DEPTH)
part = s3d.fillet(part, FILLET_RADIUS, edges="side")