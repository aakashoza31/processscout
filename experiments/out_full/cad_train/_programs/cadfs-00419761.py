import sand3d as s3d
import math

OUTER_RADIUS = 171.45
EXTRUSION_DEPTH = 9.525
ENDPOINT_X = 116.4
ENDPOINT_Y = 50.8
ARC_MID_Y = -127.0

ARC_CENTER_Y = (ENDPOINT_X**2 + ENDPOINT_Y**2 - ARC_MID_Y**2) / (2 * (ENDPOINT_Y - ARC_MID_Y))
ARC_RADIUS = math.hypot(ENDPOINT_X, ENDPOINT_Y - ARC_CENTER_Y)
START_ANGLE = math.degrees(math.atan2(ENDPOINT_Y - ARC_CENTER_Y, -ENDPOINT_X))
END_ANGLE = math.degrees(math.atan2(ENDPOINT_Y - ARC_CENTER_Y, ENDPOINT_X))
if END_ANGLE < START_ANGLE:
    END_ANGLE += 360

plate = s3d.extrude("plate", s3d.circle(OUTER_RADIUS * 2), EXTRUSION_DEPTH)
opening = s3d.extrude("opening", [s3d.arc(center=(0, ARC_CENTER_Y), r=ARC_RADIUS, start=START_ANGLE, end=END_ANGLE), (ENDPOINT_X, ENDPOINT_Y), (-ENDPOINT_X, ENDPOINT_Y)], EXTRUSION_DEPTH + 2, on=s3d.Frame((0, 0, -1)))
s3d.cut(plate, opening)