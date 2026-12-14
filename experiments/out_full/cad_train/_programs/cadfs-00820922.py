import sand3d as s3d

BASE_RADIUS = 5.5
BASE_HEIGHT = 2.0
STEM_RADIUS = 3.5
STEM_HEIGHT = 5.0
CAP_RADIUS = 4.5
CAP_HEIGHT = 3.0
BORE_RADIUS = 1.5
BORE_DEPTH = 8.0

base = s3d.cylinder("base", BASE_RADIUS * 2, BASE_HEIGHT)
stem = s3d.at(s3d.cylinder("stem", STEM_RADIUS * 2, STEM_HEIGHT), z=BASE_HEIGHT)
cap = s3d.at(s3d.cylinder("cap", CAP_RADIUS * 2, CAP_HEIGHT), z=BASE_HEIGHT + STEM_HEIGHT)
s3d.join(base, stem, cap)
s3d.hole(base, BORE_RADIUS * 2, depth=BORE_DEPTH)
