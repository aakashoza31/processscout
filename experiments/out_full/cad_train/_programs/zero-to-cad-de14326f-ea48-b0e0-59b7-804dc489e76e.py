import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 20.0
FLANGE_THICKNESS = 10.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 8.0
SEAL_DIAMETER = 30.0
SEAL_DEPTH = 4.0
CHAMFER_SIZE = 0.8
BOLT_HOLE_DIAMETER = 5.0
BOLT_CIRCLE_DIAMETER = 60.0
NUM_BOLT_HOLES = 4

base = s3d.extrude("Flanged seal plate", s3d.circle(OUTER_DIAMETER), FLANGE_THICKNESS)
s3d.hole(base, INNER_DIAMETER)
rib = s3d.at(s3d.tube("Rib", OUTER_DIAMETER + 2 * RIB_WIDTH, OUTER_DIAMETER - 1.0, RIB_HEIGHT), z=FLANGE_THICKNESS)
s3d.join(base, rib)
s3d.pocket(base, s3d.circle(SEAL_DIAMETER), depth=SEAL_DEPTH, on=base.face("top"))
s3d.hole(base, BOLT_HOLE_DIAMETER, on=s3d.ring(NUM_BOLT_HOLES, BOLT_CIRCLE_DIAMETER / 2))
s3d.chamfer(base, CHAMFER_SIZE, angle=30)