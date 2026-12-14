import sand3d as s3d
import math

HALF_WIDTH = 295
ARC_END_Y = 12.5
ARC_MID_Y = -12.5
TOP_Y = 142.5
EXTRUSION_DEPTH = 25

ARC_CENTER_Y = (HALF_WIDTH ** 2 + ARC_END_Y ** 2 - ARC_MID_Y ** 2) / (2 * (ARC_END_Y - ARC_MID_Y))
ARC_RADIUS = math.sqrt(HALF_WIDTH ** 2 + (ARC_END_Y - ARC_CENTER_Y) ** 2)
LEFT_ANGLE = math.degrees(math.atan2(ARC_END_Y - ARC_CENTER_Y, -HALF_WIDTH))
RIGHT_ANGLE = math.degrees(math.atan2(ARC_END_Y - ARC_CENTER_Y, HALF_WIDTH))
PROFILE_CENTER_Y = (TOP_Y + ARC_MID_Y) / 2

profile = s3d.poly([
    (-HALF_WIDTH, ARC_END_Y - PROFILE_CENTER_Y),
    s3d.arc(center=(0, ARC_CENTER_Y - PROFILE_CENTER_Y), r=ARC_RADIUS, start=LEFT_ANGLE, end=RIGHT_ANGLE),
    (HALF_WIDTH, TOP_Y - PROFILE_CENTER_Y),
    (-HALF_WIDTH, TOP_Y - PROFILE_CENTER_Y),
])
part = s3d.extrude("Extruded_Profile", profile, EXTRUSION_DEPTH)