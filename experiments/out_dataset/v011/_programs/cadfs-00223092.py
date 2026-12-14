import sand3d as s3d

BASE_RADIUS = 14
BASE_DEPTH = 32
COLLAR_RADIUS = 4
COLLAR_DEPTH = 6
COLLAR_START = BASE_DEPTH + 2
SHOULDER_RADIUS = 4.5
SHOULDER_DEPTH = 2
STEM_RADIUS = 2
STEM_DEPTH = 13
STEM_START = BASE_DEPTH + SHOULDER_DEPTH
CHAMFER_WIDTH = 0.5
CHAMFER_TOP_RADIUS = STEM_RADIUS - CHAMFER_WIDTH
HOLE_RADIUS = 2
HOLE_DEPTH = 5
HOLE_X_OFFSET = 8
HOLE_Y_OFFSET = 9.5

part = s3d.cylinder("Part", BASE_RADIUS * 2, BASE_DEPTH)
shoulder = s3d.at(s3d.cylinder("Shoulder", SHOULDER_RADIUS * 2, SHOULDER_DEPTH), z=BASE_DEPTH)
s3d.join(part, shoulder)
collar = s3d.at(s3d.cylinder("Collar", COLLAR_RADIUS * 2, COLLAR_DEPTH), z=COLLAR_START)
s3d.join(part, collar)
stem_straight_depth = STEM_DEPTH - CHAMFER_WIDTH
stem = s3d.at(s3d.cylinder("Stem", STEM_RADIUS * 2, stem_straight_depth), z=STEM_START)
s3d.join(part, stem)
top_chamfer = s3d.at(s3d.cone("StemChamfer", STEM_RADIUS * 2, CHAMFER_WIDTH, d2=CHAMFER_TOP_RADIUS * 2), z=STEM_START + stem_straight_depth)
s3d.join(part, top_chamfer)
bottom = s3d.bbox(part, "-Z")
s3d.hole(part, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=[bottom.move(x=-HOLE_X_OFFSET), bottom.move(x=HOLE_X_OFFSET), bottom.move(y=-HOLE_Y_OFFSET), bottom.move(y=HOLE_Y_OFFSET)])