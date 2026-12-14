import sand3d as s3d

FLANGE_DIAMETER = 80.0
FLANGE_THICKNESS = 12.0
HUB_DIAMETER = 30.0
HUB_LENGTH = 20.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 2.0
CHAMFER_DISTANCE = 0.5
BOLT_HOLE_DIA = 5.0
BOLT_PATTERN_RADIUS = 30.0
NUM_BOLT_HOLES = 4
BACK_CAVITY_DEPTH = 5.0
BACK_CAVITY_RADIUS = 35.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_DEPTH = 2.0

part = s3d.cylinder("result", FLANGE_DIAMETER, FLANGE_THICKNESS)
groove = s3d.extrude("groove", s3d.rect(FLANGE_DIAMETER, GROOVE_WIDTH), GROOVE_DEPTH)
s3d.cut(part, groove)
s3d.chamfer(part, CHAMFER_DISTANCE, angle=30)
s3d.hole(part, BOLT_HOLE_DIA, on=s3d.ring(NUM_BOLT_HOLES, BOLT_PATTERN_RADIUS))
hub = s3d.at(s3d.cylinder("hub", HUB_DIAMETER, HUB_LENGTH), z=FLANGE_THICKNESS)
s3d.join(part, hub)
cavity = s3d.at(s3d.cylinder("back cavity", BACK_CAVITY_RADIUS * 2, BACK_CAVITY_DEPTH), z=-BACK_CAVITY_DEPTH + FLANGE_THICKNESS / 1000)
s3d.cut(part, cavity)
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_DEPTH)
ribs = [s3d.at(s3d.copy(rib), x=BOLT_PATTERN_RADIUS, z=0), s3d.at(s3d.copy(rib), x=-BOLT_PATTERN_RADIUS, z=0), s3d.at(s3d.copy(rib), y=BOLT_PATTERN_RADIUS, z=0), s3d.at(rib, y=-BOLT_PATTERN_RADIUS, z=0)]
s3d.join(part, ribs)