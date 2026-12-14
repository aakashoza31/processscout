import sand3d as s3d

BASE_RADIUS = 17.5
BASE_THICKNESS = 3.0
STEM_RADIUS = 4.0
STEM_HEIGHT = 55.0
TOP_RADIUS = 10.0
TOP_THICKNESS = 3.0
HOLE_RADIUS = 1.5
HOLE_DEPTH = 25.0

base = s3d.cylinder("Base flange", BASE_RADIUS * 2, BASE_THICKNESS)
stem = s3d.cylinder("Stem", STEM_RADIUS * 2, STEM_HEIGHT)
top = s3d.at(s3d.cylinder("Top flange", TOP_RADIUS * 2, TOP_THICKNESS), z=STEM_HEIGHT)
s3d.join(base, stem, top)
s3d.hole(base, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=base.face("top"))