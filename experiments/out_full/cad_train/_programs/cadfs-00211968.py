import sand3d as s3d
import math

OUTER_RADIUS = 104.775
INNER_RADIUS = 101.6
CHORD_Y = -15.875
HOLE_RADIUS = 15.875
HOLE_CENTER_Y = 6.35
MAIN_DEPTH = 19.05
CAP_DEPTH = 3.175
TOTAL_DEPTH = MAIN_DEPTH + 2 * CAP_DEPTH

CHORD_HALF_WIDTH = math.sqrt(OUTER_RADIUS ** 2 - CHORD_Y ** 2)
PROFILE_CENTER_Y = (OUTER_RADIUS + CHORD_Y) / 2
profile = s3d.poly([
    s3d.arc(center=(0, -PROFILE_CENTER_Y), r=OUTER_RADIUS, start=math.degrees(math.asin(CHORD_Y / OUTER_RADIUS)), end=180 - math.degrees(math.asin(CHORD_Y / OUTER_RADIUS))),
    (CHORD_HALF_WIDTH, CHORD_Y - PROFILE_CENTER_Y),
])
plate = s3d.extrude("Clipped circular plate", profile, TOTAL_DEPTH)
s3d.hole(plate, HOLE_RADIUS * 2, on=(0, HOLE_CENTER_Y - PROFILE_CENTER_Y))