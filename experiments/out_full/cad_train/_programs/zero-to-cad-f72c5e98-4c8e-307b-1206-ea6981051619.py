import sand3d as s3d

HANDLE_LENGTH = 80.0
SHAFT_RADIUS = 8.0
GRIP_RADIUS = 12.0
GRIP_LENGTH = 30.0
SHAFT_LENGTH = HANDLE_LENGTH - GRIP_LENGTH
KNURL_COUNT = 12
KNURL_WIDTH = 2.0
KNURL_DEPTH = 1.0

body = s3d.cylinder("Handle", SHAFT_RADIUS * 2, SHAFT_LENGTH)
grip = s3d.at(s3d.cylinder("grip", GRIP_RADIUS * 2, GRIP_LENGTH), z=SHAFT_LENGTH)
s3d.join(body, grip)

groove = s3d.at(s3d.box("groove", KNURL_WIDTH, KNURL_DEPTH, GRIP_LENGTH + 2.0), x=GRIP_RADIUS - KNURL_DEPTH / 2, z=SHAFT_LENGTH - 1.0)
s3d.cut(body, s3d.at(groove, on=s3d.ring(KNURL_COUNT, 0).turn()))