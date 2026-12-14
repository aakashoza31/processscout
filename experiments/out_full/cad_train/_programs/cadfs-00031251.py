import sand3d as s3d
import math

BULB_RADIUS = 15.0
HALF_LENGTH = 12.5
AXIS_OFFSET = 2.5
MIRROR_OFFSET = 7.5

meridian = s3d.spline([(AXIS_OFFSET, -HALF_LENGTH), (AXIS_OFFSET + BULB_RADIUS / math.sqrt(2), -HALF_LENGTH / math.sqrt(2)), (AXIS_OFFSET + BULB_RADIUS, 0), (AXIS_OFFSET + BULB_RADIUS / math.sqrt(2), HALF_LENGTH / math.sqrt(2)), (AXIS_OFFSET, HALF_LENGTH)], tangents=((1, 0), (-1, 0)))
profile = [meridian, (0, HALF_LENGTH), (0, -HALF_LENGTH), (AXIS_OFFSET, -HALF_LENGTH)]
body = s3d.revolve("body", profile, angle=360)
body = s3d.at(body, rx=90, y=-MIRROR_OFFSET * 2, z=BULB_RADIUS + AXIS_OFFSET - 0.0489)
body2 = s3d.at(s3d.copy(body), y=0)
body3 = s3d.at(s3d.copy(body), y=MIRROR_OFFSET * 2)
s3d.join(body, body2, body3)