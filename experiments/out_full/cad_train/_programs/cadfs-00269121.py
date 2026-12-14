import sand3d as s3d

PLATE_WIDTH = 330.0
PLATE_HEIGHT = 305.0
PLATE_THICKNESS = 3.2
CORNER_RADIUS = 10.0
HOLE_D6_DIAMETER = 3.7973
HOLE_M3_DIAMETER = 3.3
HOLE_D4_DIAMETER = 3.2639

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, HOLE_D6_DIAMETER, on=[(-125.0, 137.5), (150.0, 137.5), (150.0, -137.5), (-125.0, -137.5)])
s3d.hole(plate, HOLE_M3_DIAMETER, on=[(-142.14, 145.95), (0.1, 145.95), (72.49, 145.95), (-154.84, -11.53), (0.1, -11.53), (72.49, -11.53), (72.49, -135.99), (0.1, -135.99), (-154.84, -135.99)])
s3d.hole(plate, HOLE_M3_DIAMETER, on=[(-147.9, 125.4), (-75.9, 125.4), (-147.9, 53.4), (-75.9, 53.4), (-36.0, 53.4), (36.0, 53.4), (-36.0, 125.4), (36.0, 125.4)])
s3d.hole(plate, HOLE_M3_DIAMETER, on=[(75.9, 53.4), (147.9, 53.4), (75.9, 125.4), (147.9, 125.4), (-36.0, -125.4), (36.0, -125.4), (-36.0, -53.4), (36.0, -53.4)])
s3d.hole(plate, HOLE_D4_DIAMETER, on=[(-110.0, 134.5), (-20.0, 134.5)])