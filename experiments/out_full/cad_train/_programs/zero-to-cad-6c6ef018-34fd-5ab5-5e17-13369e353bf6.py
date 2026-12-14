import sand3d as s3d

CROSS_WIDTH = 100
CROSS_BAR_WIDTH = 20
CROSS_THICKNESS = 5
HOLE_DIAMETER = 15
CUTTER_EXTRA_DEPTH = CROSS_THICKNESS / 2
CUTTER_DEPTH = CROSS_THICKNESS + CUTTER_EXTRA_DEPTH * 2

horizontal = s3d.extrude("Horizontal bar", s3d.rect(CROSS_WIDTH, CROSS_BAR_WIDTH), CROSS_THICKNESS)
vertical = s3d.extrude("Vertical bar", s3d.rect(CROSS_BAR_WIDTH, CROSS_WIDTH), CROSS_THICKNESS)
cross = s3d.join(horizontal, vertical)
s3d.hole(cross, HOLE_DIAMETER)
