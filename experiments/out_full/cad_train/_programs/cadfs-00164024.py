import sand3d as s3d

OVERALL_WIDTH = 203.2
OVERALL_HEIGHT = 69.85
THICKNESS = 5.207
CORNER_RADIUS = 5.08

plate = s3d.extrude("plate", s3d.rect(OVERALL_WIDTH, OVERALL_HEIGHT, r=CORNER_RADIUS), THICKNESS)
plate = s3d.at(plate, z=THICKNESS)
notch_profile = s3d.rect(1, 1)
