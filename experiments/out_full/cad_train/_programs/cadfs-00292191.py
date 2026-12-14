import sand3d as s3d
import math

BASE_RADIUS = 12.0
BASE_HEIGHT = 7.5
CONE_HEIGHT = 5.0
CONE_DRAFT_ANGLE = 63.0
STEM_HEIGHT = 4.0
BUTTON_RADIUS = 2.82
BUTTON_HEIGHT = 3.0
BORE_RADIUS = 0.9

cone_top_radius = max(BASE_RADIUS - CONE_HEIGHT * math.tan(math.radians(CONE_DRAFT_ANGLE)), 0.1)
base = s3d.cylinder("Part", 2 * BASE_RADIUS, BASE_HEIGHT)
taper = s3d.at(s3d.extrude("Taper", s3d.circle(2 * BASE_RADIUS), CONE_HEIGHT, taper=CONE_DRAFT_ANGLE), z=BASE_HEIGHT)
s3d.join(base, taper)
stem = s3d.at(s3d.cylinder("Stem", 2 * cone_top_radius, STEM_HEIGHT), z=BASE_HEIGHT + CONE_HEIGHT)
s3d.join(base, stem)
button = s3d.at(s3d.cylinder("Button", 2 * BUTTON_RADIUS, BUTTON_HEIGHT), z=BASE_HEIGHT + CONE_HEIGHT + STEM_HEIGHT)
s3d.join(base, button)
s3d.hole(base, 2 * BORE_RADIUS, depth=BUTTON_HEIGHT + 2.0, on=s3d.Frame((0, 0, BASE_HEIGHT + CONE_HEIGHT + STEM_HEIGHT + BUTTON_HEIGHT)))