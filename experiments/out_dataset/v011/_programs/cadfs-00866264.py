import sand3d as s3d
import math

HALF_WIDTH = 1219.2
SIDE_Y = 457.2
ARC_SAGITTA = 609.6 - SIDE_Y
THICKNESS = 28.575
START_OFFSET = 25.4
ARC_SEGMENTS = 64

ARC_RADIUS = (HALF_WIDTH**2 + ARC_SAGITTA**2) / (2 * ARC_SAGITTA)
TOP_CENTER_Y = SIDE_Y + ARC_SAGITTA - ARC_RADIUS
END_ANGLE = math.degrees(math.asin(HALF_WIDTH / ARC_RADIUS))
BOTTOM_CENTER_Y = -TOP_CENTER_Y
profile = s3d.poly([
    s3d.arc(center=(0, TOP_CENTER_Y), r=ARC_RADIUS, start=90 - END_ANGLE, end=90 + END_ANGLE),
    s3d.arc(center=(0, BOTTOM_CENTER_Y), r=ARC_RADIUS, start=270 - END_ANGLE, end=270 + END_ANGLE),
])
plate = s3d.extrude("Curved plate", profile, THICKNESS)
s3d.at(plate, z=START_OFFSET)