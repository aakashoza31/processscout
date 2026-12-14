import sand3d as s3d
BASE_RADIUS = 550
BASE_THICKNESS = 20
STEM_RADIUS = 70
STEM_HEIGHT = 700
TOP_RADIUS = 275
TOP_THICKNESS = 20
base = s3d.cylinder("base", 2 * BASE_RADIUS, BASE_THICKNESS)
stem = s3d.at(s3d.cylinder("stem", 2 * STEM_RADIUS, STEM_HEIGHT), z=BASE_THICKNESS)
top = s3d.at(s3d.cylinder("top", 2 * TOP_RADIUS, TOP_THICKNESS), z=BASE_THICKNESS + STEM_HEIGHT)
solid = s3d.join(base, stem, top)