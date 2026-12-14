import sand3d as s3d
import math

ARC_RADIUS = 6.35
HALF_CHORD = 1.5875
LEFT_OFFSET = 7.94
EXTRUDE_DEPTH = 127
EXTRUDE_OFFSET = 25.4

chord_x = -math.sqrt(ARC_RADIUS ** 2 - HALF_CHORD ** 2)
lower_angle = 180 + math.degrees(math.asin(HALF_CHORD / ARC_RADIUS))
upper_angle = 360 + 180 - math.degrees(math.asin(HALF_CHORD / ARC_RADIUS))
x_shift = (LEFT_OFFSET - ARC_RADIUS) / 2
profile = s3d.poly([
    s3d.arc(center=(x_shift, 0), r=ARC_RADIUS, start=lower_angle, end=upper_angle),
    (-LEFT_OFFSET + x_shift, HALF_CHORD),
    (-LEFT_OFFSET + x_shift, -HALF_CHORD),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUDE_DEPTH)