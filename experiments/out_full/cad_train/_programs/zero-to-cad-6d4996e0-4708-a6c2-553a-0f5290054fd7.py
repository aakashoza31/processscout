import sand3d as s3d

HUB_DIAMETER = 40.0
HUB_HEIGHT = 20.0
STRUT_LENGTH = 80.0
STRUT_WIDTH = 12.0
STRUT_THICKNESS = 8.0
FILLET_RADIUS = 1.0
CHAMFER_SIZE = 0.8
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 15.0

hub = s3d.at(s3d.cylinder("cross_hub", HUB_DIAMETER, HUB_HEIGHT), z=STRUT_THICKNESS / 2)
s3d.fillet(hub, FILLET_RADIUS, edges="top bottom")
strut_x = s3d.box("strut_x", STRUT_LENGTH, STRUT_WIDTH, STRUT_THICKNESS)
s3d.chamfer(strut_x, CHAMFER_SIZE)
strut_y = s3d.box("strut_y", STRUT_WIDTH, STRUT_LENGTH, STRUT_THICKNESS)
s3d.chamfer(strut_y, CHAMFER_SIZE)
s3d.join(hub, strut_x, strut_y)
s3d.hole(hub, HOLE_DIAMETER, on=s3d.ring(4, HOLE_OFFSET))