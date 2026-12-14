import sand3d as s3d
BASE_RADIUS = 25
BASE_HEIGHT = 5
STEM_RADIUS = 15
STEM_HEIGHT = 50
BORE_RADIUS = 3
base = s3d.tube("flanged base", BASE_RADIUS * 2, BORE_RADIUS * 2, BASE_HEIGHT)
stem = s3d.at(s3d.tube("stem", STEM_RADIUS * 2, BORE_RADIUS * 2, STEM_HEIGHT - BASE_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, stem)