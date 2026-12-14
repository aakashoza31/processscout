import sand3d as s3d
import math

INITIAL_RADIUS = 10.0
RADIUS_STEP = 0.5
SEGMENT_COUNT = 20
SEGMENT_LENGTH = 1.0
START_Z = 25.0

body = s3d.extrude("Stepped taper", s3d.circle(INITIAL_RADIUS * 2), (SEGMENT_COUNT - 1) * SEGMENT_LENGTH, taper=math.degrees(math.atan(RADIUS_STEP / SEGMENT_LENGTH)))
