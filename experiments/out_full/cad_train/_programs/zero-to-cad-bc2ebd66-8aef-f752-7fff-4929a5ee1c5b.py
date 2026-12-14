import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_OUTER_DIA = 70.0
FRAME_INNER_DIA = 50.0
FRAME_HEIGHT = 8.0
SCREW_HOLE_DIA = 5.0
INNER_FILLET_RADIUS = 1.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 12.0
RIB_SPACING_X = 20.0
RIB_SPACING_Y = 20.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=INNER_FILLET_RADIUS), BASE_THICKNESS)
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_WIDTH, r=INNER_FILLET_RADIUS), RIB_HEIGHT), on=s3d.grid(3, 2, RIB_SPACING_X, RIB_SPACING_Y), z=-RIB_HEIGHT)
s3d.join(base, ribs)
outer = s3d.at(s3d.cylinder("frame", FRAME_OUTER_DIA, FRAME_HEIGHT), z=BASE_THICKNESS)
inner = s3d.at(s3d.cylinder("frame_opening", FRAME_INNER_DIA, FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.cut(outer, inner)
s3d.join(base, outer)
s3d.hole(base, SCREW_HOLE_DIA, on=s3d.ring(8, FRAME_INNER_DIA / 2 - 5.0))