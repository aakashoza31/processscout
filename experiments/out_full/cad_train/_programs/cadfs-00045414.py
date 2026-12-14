import sand3d as s3d
import math

OUTER_RADIUS = 23.75
BODY_LENGTH = 40.0
AXIAL_HOLE_RADIUS = 2.5
GROOVE_RADIUS = 1.5
RIM_FILLET_RADIUS = 0.2
PATTERN_ANGLE = 10.0
PATTERN_COUNT = 36
GROOVE_CENTER_Y = 15.19
GROOVE_CENTER_Z = 18.25
GROOVE_CENTER_RADIUS = math.sqrt(GROOVE_CENTER_Y**2 + GROOVE_CENTER_Z**2)
GROOVE_START_ANGLE = math.degrees(math.atan2(GROOVE_CENTER_Z, GROOVE_CENTER_Y))

body = s3d.at(s3d.cylinder("body", 2 * OUTER_RADIUS, BODY_LENGTH), ry=90, x=-BODY_LENGTH / 2, z=OUTER_RADIUS)
end = s3d.Frame(origin=(-BODY_LENGTH / 2, 0, OUTER_RADIUS), normal=(-1, 0, 0), up=(0, 0, 1))
s3d.hole(body, 2 * AXIAL_HOLE_RADIUS, on=end)
groove_frames = s3d.ring(PATTERN_COUNT, GROOVE_CENTER_RADIUS, start=GROOVE_START_ANGLE, on=end)
s3d.hole(body, 2 * GROOVE_RADIUS, on=groove_frames)
s3d.fillet(body, RIM_FILLET_RADIUS, edges="top bottom")