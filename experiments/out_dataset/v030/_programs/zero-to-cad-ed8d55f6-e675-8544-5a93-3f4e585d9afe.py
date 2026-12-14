import sand3d as s3d

BODY_DIAMETER = 40.0
BODY_LENGTH = 80.0
WALL_THICKNESS = 3.0
BLIND_HOLE_DIAMETER = 12.0
BLIND_HOLE_DEPTH = 30.0
KNURL_WIDTH = 4.0
KNURL_HEIGHT = 6.0
KNURL_DEPTH = 1.5
KNURL_PITCH = 8.0
CHAMFER_SIZE = 0.8

outer_radius = BODY_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
body = s3d.revolve("body", [(inner_radius, 0), (outer_radius, 0), (outer_radius, BODY_LENGTH - CHAMFER_SIZE), (outer_radius - CHAMFER_SIZE, BODY_LENGTH), (inner_radius + CHAMFER_SIZE, BODY_LENGTH), (inner_radius, BODY_LENGTH - CHAMFER_SIZE)])

def knurl(z):
    cutter = s3d.box("knurl cutter", KNURL_DEPTH + WALL_THICKNESS, KNURL_WIDTH, KNURL_HEIGHT)
    return s3d.at(cutter, x=outer_radius + WALL_THICKNESS / 4, z=z)

s3d.cut(body, knurl(4.0), knurl(12.0), knurl(20.0), knurl(28.0), knurl(36.0))