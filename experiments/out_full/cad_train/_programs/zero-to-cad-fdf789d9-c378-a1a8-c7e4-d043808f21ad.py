import sand3d as s3d

OUTER_DIA = 80
INNER_DIA = 40
PLATE_THK = 5
RECESS_DIA = 30
RECESS_DEPTH = 2
BEVEL_SIZE = 0.5
HOLE_DIA = 5
HOLE_COUNT = 8
RIB_WIDTH = 4
RIB_HEIGHT = 2
RIB_OFFSET = 10

base = s3d.cylinder("base", OUTER_DIA, PLATE_THK)
s3d.pocket(base, s3d.circle(RECESS_DIA), depth=RECESS_DEPTH, on=base.face("top"))
s3d.hole(base, HOLE_DIA)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, OUTER_DIA / 2 - RIB_OFFSET, RIB_HEIGHT), on=s3d.ring(4, OUTER_DIA / 2 - RIB_OFFSET - (OUTER_DIA / 2 - RIB_OFFSET) / 2).move(z=-RIB_HEIGHT))
s3d.join(base, ribs)