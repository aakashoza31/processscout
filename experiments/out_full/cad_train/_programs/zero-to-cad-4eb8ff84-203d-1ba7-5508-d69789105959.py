import sand3d as s3d

STEM_LENGTH = 70.0
STEM_RADIUS = 12.0
LIP_HEIGHT = 8.0
LIP_THICKNESS = 2.0
SPLIT_ANGLE = 45.0
CHAMFER_DIST = 0.5
HALF_BOX_WIDTH = STEM_RADIUS * 4
HALF_BOX_HEIGHT = STEM_LENGTH * 2

base = s3d.cylinder("Stem", STEM_RADIUS * 2, STEM_LENGTH)
lip = s3d.at(s3d.cylinder("Lip", (STEM_RADIUS + LIP_THICKNESS) * 2, LIP_HEIGHT), z=STEM_LENGTH - LIP_HEIGHT)
s3d.join(base, lip)
cutter = s3d.extrude("Split cutter", s3d.rect(HALF_BOX_WIDTH, HALF_BOX_WIDTH), HALF_BOX_HEIGHT, both=True, on=s3d.Frame((0, 0, STEM_LENGTH / 2)).turn(rx=SPLIT_ANGLE))
s3d.intersect(base, cutter)
s3d.chamfer(base, CHAMFER_DIST)