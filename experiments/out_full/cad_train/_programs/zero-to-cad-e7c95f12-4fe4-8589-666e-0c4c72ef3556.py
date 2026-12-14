import sand3d as s3d

BODY_DIAMETER = 60.0
BODY_HEIGHT = 30.0
FLANGE_OUTER_DIAMETER = 80.0
FLANGE_HEIGHT = 10.0
RIB_COUNT = 6
RIB_WIDTH = 5.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0
SHAFT_HOLE_DIAMETER = 8.0
CHAMFER = 0.3

base = s3d.cylinder("body", BODY_DIAMETER, BODY_HEIGHT)
flange = s3d.at(s3d.cylinder("flange", FLANGE_OUTER_DIAMETER, FLANGE_HEIGHT), z=BODY_HEIGHT)
s3d.join(base, flange)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, FLANGE_OUTER_DIAMETER / 2 - RIB_THICKNESS / 2), z=BODY_HEIGHT + FLANGE_HEIGHT)
s3d.join(base, ribs)
s3d.hole(base, SHAFT_HOLE_DIAMETER)
s3d.chamfer(base, CHAMFER, edges="side")