import sand3d as s3d

BASE_OUTER_DIA = 80.0
BASE_INNER_DIA = 70.0
BASE_HEIGHT = 15.0
FLANGE_OVERHANG = 15.0
FLANGE_THICKNESS = 5.0
BOLT_HOLE_DIA = 4.0
BOLT_HOLE_COUNT = 4
INSERT_DIA = 12.0
INSERT_LENGTH = 20.0
CHAMFER_SIZE = 1.0
RIB_WIDTH = 5.0
RIB_DEPTH = 10.0
RIB_HEIGHT = 5.0
RIB_COUNT = 4

base = s3d.cylinder("base", BASE_INNER_DIA, BASE_HEIGHT)
flange = s3d.at(s3d.cylinder("flange", BASE_OUTER_DIA, FLANGE_THICKNESS), z=BASE_HEIGHT)
s3d.join(base, flange)
s3d.hole(base, INSERT_DIA, depth=BASE_HEIGHT + FLANGE_THICKNESS)
insert = s3d.cylinder("insert", INSERT_DIA, INSERT_LENGTH)
s3d.join(base, insert)
hole_radius = BASE_OUTER_DIA / 2 - FLANGE_OVERHANG / 2
s3d.hole(base, BOLT_HOLE_DIA, depth=INSERT_LENGTH + RIB_HEIGHT + 1, on=s3d.ring(BOLT_HOLE_COUNT, hole_radius))
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), z=BASE_HEIGHT + FLANGE_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, 0))
s3d.join(base, ribs)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")