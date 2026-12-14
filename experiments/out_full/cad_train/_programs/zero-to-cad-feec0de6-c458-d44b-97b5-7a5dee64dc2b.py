import sand3d as s3d

HUB_DIAMETER = 30.0
LOFT_HEIGHT = 60.0
OVAL_WIDTH = 80.0
OVAL_HEIGHT = 40.0
HOLE_DIAMETER = 8.0
HOLE_SPACING = 30.0
CHAMFER_SIZE = 1.0

part = s3d.loft("LoftedHubOvalPart",
    s3d.at(s3d.circle(HUB_DIAMETER), z=0),
    s3d.at(s3d.ellipse(OVAL_WIDTH, OVAL_HEIGHT), z=LOFT_HEIGHT))
s3d.hole(part, HOLE_DIAMETER, on=(0, 0))
s3d.chamfer(part, CHAMFER_SIZE, angle=28.65)