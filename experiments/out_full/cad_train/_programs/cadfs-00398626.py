import sand3d as s3d

OUTER_WIDTH = 37.35
OUTER_HEIGHT = 77.0
PLATE_THICKNESS = 2.0
OUTER_CORNER_RADIUS = 1.0
WINDOW_WIDTH = 14.55
WINDOW_HEIGHT = 26.48
WINDOW_CORNER_RADIUS = 3.0
HOLE_DIAMETER = 4.0

plate = s3d.extrude("plate", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=OUTER_CORNER_RADIUS), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(WINDOW_WIDTH, WINDOW_HEIGHT, r=WINDOW_CORNER_RADIUS), depth=PLATE_THICKNESS, on=plate.face("top").move(x=-8.35, y=-19.26))
# Hole centres from the source sketch, rounded to 0.01 mm.
HOLE_CENTRES = [(-13.11, -35.50), (10.18, 23.25), (10.18, 5.72), (10.18, -10.50), (10.18, -27.30), (-15.68, 35.50)]
s3d.hole(plate, HOLE_DIAMETER, on=HOLE_CENTRES)