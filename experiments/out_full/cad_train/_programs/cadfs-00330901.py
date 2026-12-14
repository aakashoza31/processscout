import sand3d as s3d
import math
OUTER_RADIUS = 70.41
THICKNESS = 5
HOLE_RADIUS = 15.71
HOLE_X = -30.73
HOLE_Y = -27.51
PATTERN_ANGLE = 200
PATTERN_COUNT = 6
PATTERN_STEP = PATTERN_ANGLE / (PATTERN_COUNT - 1)
PATTERN_RADIUS = 1.35 * math.hypot(HOLE_X, HOLE_Y)
PATTERN_START = math.degrees(math.atan2(-HOLE_Y, -HOLE_X))

frames = s3d.ring(PATTERN_COUNT, PATTERN_RADIUS, start=PATTERN_START, angle=PATTERN_ANGLE)
disks = s3d.at(s3d.extrude("PatternDisk", s3d.circle(2 * OUTER_RADIUS), THICKNESS), on=frames)
plate = s3d.merge(*disks)
s3d.hole(plate, 2 * HOLE_RADIUS, on=(HOLE_X, HOLE_Y))