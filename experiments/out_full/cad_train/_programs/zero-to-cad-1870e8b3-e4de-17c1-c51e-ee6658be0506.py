import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 12.0
BOSS_DIAMETER = 20.0
THICKNESS = 10.0
BOSS_HEIGHT = 10.0
CUTOUT_WIDTH = 5.0
CUTOUT_DEPTH = 15.0
NUM_CUTOUTS = 8
FILLET_RADIUS = 2.0

plate = s3d.cylinder("Result", OUTER_DIAMETER, THICKNESS)
cutout_profile = s3d.rect(CUTOUT_WIDTH, CUTOUT_DEPTH, r=FILLET_RADIUS)
cutter = s3d.extrude("cutout", cutout_profile, THICKNESS * 1.2)
s3d.cut(plate, s3d.at(cutter, on=s3d.ring(NUM_CUTOUTS, OUTER_DIAMETER / 2 - CUTOUT_DEPTH / 2)))