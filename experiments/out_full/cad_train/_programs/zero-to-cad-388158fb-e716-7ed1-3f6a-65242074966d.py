import sand3d as s3d
import math

SMALL_RADIUS = 30.0
SHOULDER_RADIUS = 45.0
BODY_LENGTH = 40.0
SHOULDER_LENGTH = 10.0
DIAMOND_WIDTH = 15.0
SEGMENT_COUNT = 128

body = s3d.cylinder("body", SMALL_RADIUS * 2, BODY_LENGTH)
shoulder = s3d.at(s3d.cylinder("shoulder", SHOULDER_RADIUS * 2, SHOULDER_LENGTH), z=BODY_LENGTH)
body = s3d.join(body, shoulder)
square_side = DIAMOND_WIDTH / math.sqrt(2.0)
cutter = s3d.at(s3d.extrude("square_through_cutter", s3d.rect(square_side, square_side), BODY_LENGTH + SHOULDER_LENGTH + 2 * (SHOULDER_RADIUS + DIAMOND_WIDTH)), z=-(SHOULDER_RADIUS + DIAMOND_WIDTH))
cutter = s3d.at(cutter, rz=45)
body = s3d.cut(body, cutter)