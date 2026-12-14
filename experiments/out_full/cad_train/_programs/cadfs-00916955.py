import sand3d as s3d

MAIN_RADIUS = 10.0
MAIN_LENGTH = 285.0
BORE_RADIUS = 6.0
BORE_DEPTH = 25.0
STEM_RADIUS = 5.0
STEM_LENGTH = 25.0

body = s3d.at(s3d.cylinder("body", MAIN_RADIUS * 2, MAIN_LENGTH), z=STEM_LENGTH)
stem = s3d.cylinder("stem", STEM_RADIUS * 2, STEM_LENGTH)
s3d.join(body, stem)
s3d.hole(body, BORE_RADIUS * 2, depth=BORE_DEPTH, on=s3d.Frame((0, 0, STEM_LENGTH + MAIN_LENGTH)))