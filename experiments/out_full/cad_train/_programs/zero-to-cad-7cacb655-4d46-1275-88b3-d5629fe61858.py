import sand3d as s3d

OUTER_DIAMETER = 80.0
THICKNESS = 10.0
BORE_DIAMETER = 20.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_SPACING_RADIUS = 30.0
NUM_RIBS = 6
HEAD_DIAMETER = 12.0
HEAD_DEPTH = 3.0
HEAD_ANGLE = 82.0
NUM_HEADS = 8

base = s3d.cylinder("base", OUTER_DIAMETER, THICKNESS)
s3d.hole(base, BORE_DIAMETER)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), on=s3d.ring(NUM_RIBS, RIB_SPACING_RADIUS), z=THICKNESS)
s3d.join(base, ribs)
head_circle_radius = BORE_DIAMETER / 2 + (OUTER_DIAMETER - BORE_DIAMETER) / 4
s3d.hole(base, HEAD_DIAMETER, on=s3d.ring(NUM_HEADS, head_circle_radius))