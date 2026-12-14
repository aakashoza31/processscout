import sand3d as s3d

OUTER_DIA = 80
THICKNESS = 15
SEAT_DIA = 40
SEAT_DEPTH = 10
TAPER_HEIGHT = 8
HOLE_DIA = 5
COUNTERBORE_DIA = 8
COUNTERBORE_DEPTH = 3
HOLE_CLEARANCE = 5
CHAMFER_DIM = 0.8
RIB_WIDTH = 5
RIB_LENGTH = OUTER_DIA / 2 - 10
RIB_HEIGHT = 6

base = s3d.cylinder("parametric_part", OUTER_DIA, THICKNESS)
s3d.pocket(base, s3d.circle(SEAT_DIA), depth=SEAT_DEPTH, on=base.face("top"))
s3d.hole(base, HOLE_DIA, cbore=(COUNTERBORE_DIA, COUNTERBORE_DEPTH), on=s3d.ring(12, OUTER_DIA / 2 - HOLE_CLEARANCE))
rib = s3d.chamfer(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), CHAMFER_DIM, angle=45)
ribs = s3d.at(rib, on=s3d.ring(4, OUTER_DIA / 2 - RIB_WIDTH / 2), z=-RIB_HEIGHT)
s3d.join(base, ribs)