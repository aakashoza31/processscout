import sand3d as s3d
OUTER_HALF_WIDTH = 150.0
OUTER_HALF_HEIGHT = 100.0
CORNER_RADIUS = 8.0
PLATE_THICKNESS = 4.0
HOLE_RADIUS = 1.5
plate = s3d.extrude("rounded_plate", s3d.rect(OUTER_HALF_WIDTH * 2, OUTER_HALF_HEIGHT * 2, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=[(-142.0, 92.0), (-142.0, -92.0), (142.0, -92.0), (142.0, 92.0), (-140.0, 36.0), (-57.0, 36.0), (-57.0, -36.0), (-140.0, -36.0)])
s3d.hole(plate, HOLE_RADIUS * 2, on=[(-0.5, -36.5), (40.0, -36.5), (-0.5, 75.0), (40.0, 75.0), (142.0, -79.0), (142.0, -29.0), (142.0, 21.0), (40.0, 75.9)])