import sand3d as s3d

BODY_DIAMETER = 30.0
BODY_LENGTH = 20.0
KNURL_HEIGHT = 2.0
KNURL_WIDTH = 1.5
KNURL_COUNT = 20
HOLE_DIAMETER = 8.0
TOP_FILLET_RADIUS = 3.0

body = s3d.at(s3d.cylinder("Body", BODY_DIAMETER, BODY_LENGTH), z=1)
tooth = s3d.box("Knurl tooth", KNURL_WIDTH, BODY_LENGTH, KNURL_HEIGHT)
teeth = s3d.at(tooth, on=s3d.ring(KNURL_COUNT, 0), x=BODY_DIAMETER / 2 - KNURL_HEIGHT / 2, y=-BODY_LENGTH / 2, z=1)
s3d.join(body, teeth)
s3d.hole(body, HOLE_DIAMETER)
s3d.fillet(body, TOP_FILLET_RADIUS, edges="top")