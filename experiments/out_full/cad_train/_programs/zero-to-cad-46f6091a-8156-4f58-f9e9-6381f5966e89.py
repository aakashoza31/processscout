import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 6.0
FRAME_OUTER = 70.0
FRAME_INNER = 50.0
FRAME_HEIGHT = 10.0
BASE_FILLET = 1.0
FRAME_FILLET = 2.0
HOLE_DIA = 4.0
HOLE_SPACING = 10.0
NUM_HOLES = 9
CHAMFER_DIST = 0.5

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=BASE_FILLET), BASE_THICKNESS)
outer = s3d.at(s3d.extrude("frame", s3d.rect(FRAME_OUTER, FRAME_OUTER, r=FRAME_FILLET), FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, outer)
opening = s3d.at(s3d.extrude("opening", s3d.rect(FRAME_INNER, FRAME_INNER, r=FRAME_FILLET), FRAME_HEIGHT + BASE_THICKNESS + FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.cut(base, opening)
s3d.hole(base, HOLE_DIA, depth=FRAME_HEIGHT + 1.0, on=[(-40, -40), (-30, -30), (-20, -20), (-10, -10), (0, 0), (10, 10), (20, 20), (30, 30), (40, 40)])
