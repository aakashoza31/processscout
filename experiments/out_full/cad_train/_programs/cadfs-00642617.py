import sand3d as s3d
import math

COLLAR_RADIUS = 23.0
COLLAR_HALF_FLAT = 8.17
COLLAR_HALF_WIDTH = 21.5
COLLAR_HEIGHT = 38.0
STEM_END_RADIUS = 19.5
STEM_HALF_FLAT = 15.75
STEM_HALF_WIDTH = 11.5
STEM_HEIGHT = 93.0

collar_angle = math.degrees(math.asin(COLLAR_HALF_WIDTH / COLLAR_RADIUS))
stem_angle = math.degrees(math.asin(STEM_HALF_WIDTH / STEM_END_RADIUS))
collar_profile = s3d.poly([
    s3d.arc(center=(0, 0), r=COLLAR_RADIUS, start=180 - collar_angle, end=180 + collar_angle),
    s3d.arc(center=(0, 0), r=COLLAR_RADIUS, start=-collar_angle, end=collar_angle),
])
stem_profile = s3d.poly([
    s3d.arc(center=(0, 0), r=STEM_END_RADIUS, start=180 - stem_angle, end=180 + stem_angle),
    s3d.arc(center=(0, 0), r=STEM_END_RADIUS, start=-stem_angle, end=stem_angle),
])
s3d.extrude("collar", collar_profile, COLLAR_HEIGHT)
s3d.at(s3d.extrude("stem", stem_profile, STEM_HEIGHT), z=COLLAR_HEIGHT)