import sand3d as s3d

BASE_RADIUS = 6.5
BASE_HEIGHT = 3.0
STEM_RADIUS = 2.0
STEM_HEIGHT = 4.0
COLLAR_RADIUS = 2.5
COLLAR_HEIGHT = 3.0
RECESS_RADIUS = 6.0
RECESS_DEPTH = 2.0
BORE_RADIUS = 0.85
SEGMENT_COUNT = 64
TOTAL_HEIGHT = BASE_HEIGHT + STEM_HEIGHT + COLLAR_HEIGHT

base = s3d.cylinder("base", 2 * BASE_RADIUS, BASE_HEIGHT)
stem = s3d.at(s3d.cylinder("stem", 2 * STEM_RADIUS, STEM_HEIGHT), z=BASE_HEIGHT)
collar = s3d.at(s3d.cylinder("collar", 2 * COLLAR_RADIUS, COLLAR_HEIGHT), z=BASE_HEIGHT + STEM_HEIGHT)
s3d.join(base, stem, collar)
s3d.hole(base, 2 * RECESS_RADIUS, depth=RECESS_DEPTH, on=base.face("bottom"))
s3d.hole(base, 2 * BORE_RADIUS)