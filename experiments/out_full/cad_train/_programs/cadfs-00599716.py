import sand3d as s3d
import math

OUTER_RADIUS = 24.43
HOLE_RADIUS = 3.31
BODY_HEIGHT = 25.4
BASE_OFFSET = 25.4
HOLE_COUNT = 7
CUTTER_EXTENSION = 5.842 + 30.988

body = s3d.cylinder("Body", OUTER_RADIUS * 2, BODY_HEIGHT)
s3d.hole(body, HOLE_RADIUS * 2, on=s3d.ring(HOLE_COUNT, OUTER_RADIUS, start=math.degrees(math.atan2(-22.54, -9.43))).move(z=BODY_HEIGHT))