import sand3d as s3d

HALF_LENGTH = 50.0
HALF_WIDTH = 25.0
CORNER_RADIUS = 10.0
PLATE_THICKNESS = 10.0
LEG_RADIUS = 7.5
LEG_LENGTH = 25.0
# Leg-centre coordinates in the XY frame, rounded to 0.01 mm from the source.
LEG_CENTERS = [(-39.33, 14.86), (-38.09, -12.49), (39.80, 14.50), (40.57, -11.72)]

def leg(x, y):
    return s3d.at(s3d.cylinder("leg", 2 * LEG_RADIUS, LEG_LENGTH), x=x, y=y)

plate = s3d.at(s3d.extrude("plate", s3d.rect(2 * HALF_LENGTH, 2 * HALF_WIDTH, r=CORNER_RADIUS), PLATE_THICKNESS), z=LEG_LENGTH)
s3d.join(plate, [leg(x, y) for x, y in LEG_CENTERS])