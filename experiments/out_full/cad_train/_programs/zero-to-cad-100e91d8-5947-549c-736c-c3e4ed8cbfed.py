import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
RECT_WIDTH = 30.0

circular_body = s3d.cylinder("CircularBody", OUTER_DIAMETER, PLATE_THICKNESS)
rectangular_body = s3d.box("RectangularBody", RECT_WIDTH, OUTER_DIAMETER, PLATE_THICKNESS + PLATE_THICKNESS / 2)
rectangular_body = s3d.at(rectangular_body, z=PLATE_THICKNESS / 2 - (PLATE_THICKNESS + PLATE_THICKNESS / 2) / 2)
s3d.join(circular_body, rectangular_body)