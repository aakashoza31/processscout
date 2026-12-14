import sand3d as s3d

BASE_WIDTH = 70.0
BASE_LENGTH = 80.0
BASE_THICKNESS = 15.0
TOP_RADIUS = 30.0
TOTAL_HEIGHT = 60.0
CORNER_RADIUS = 5.0
BOLT_HOLE_DIAMETER = 6.0
FILLET_RADIUS = 2.0
GROOVE_DEPTH = 2.0
GROOVE_MARGIN = 5.0

body = s3d.loft("EngineMountPad", s3d.at(s3d.rect(BASE_WIDTH, BASE_LENGTH), z=0), s3d.at(s3d.circle(TOP_RADIUS * 2), z=TOTAL_HEIGHT))
s3d.hole(body, BOLT_HOLE_DIAMETER)
s3d.chamfer(body, FILLET_RADIUS, angle=20)
groove = s3d.at(s3d.cylinder("groove_tool", 2 * (TOP_RADIUS - GROOVE_MARGIN), GROOVE_DEPTH + BASE_THICKNESS), z=TOTAL_HEIGHT - GROOVE_DEPTH)
s3d.cut(body, groove)