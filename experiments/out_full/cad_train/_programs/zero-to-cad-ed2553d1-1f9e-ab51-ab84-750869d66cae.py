import sand3d as s3d
RECT_WIDTH = 10
RECT_HEIGHT = 5
EXTRUDE_HEIGHT = 10
TWIST_ANGLE = 20
FILLET_RADIUS = 0.5
solid = s3d.extrude("Twisted rectangle", s3d.rect(RECT_WIDTH, RECT_HEIGHT), EXTRUDE_HEIGHT, twist=TWIST_ANGLE)
s3d.chamfer(solid, FILLET_RADIUS, angle=30)
