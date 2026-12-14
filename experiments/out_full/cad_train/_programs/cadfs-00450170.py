import sand3d as s3d

HALF_LENGTH = 75.0
HALF_WIDTH = 7.5
PLATE_THICKNESS = 5.0
END_RADIUS = 7.5
FEATURE_PITCH = 15.0
FEATURE_COUNT = 5
HOLE_RADIUS_START = 4.5
HOLE_RADIUS_STEP = 0.25
PIN_RADIUS_START = 2.0
PIN_RADIUS_STEP = 0.25
PIN_TOTAL_HEIGHT = 10.0

plate = s3d.extrude("Plate", s3d.rect(2 * HALF_LENGTH, 2 * HALF_WIDTH, r=END_RADIUS), PLATE_THICKNESS)
holes = s3d.ring(FEATURE_COUNT, 0)
for index in range(FEATURE_COUNT):
    x = -HALF_LENGTH + FEATURE_PITCH / 2 + index * FEATURE_PITCH
    radius = HOLE_RADIUS_START + index * HOLE_RADIUS_STEP
    s3d.hole(plate, 2 * radius, on=(x, 0))

for index in range(FEATURE_COUNT):
    x = FEATURE_PITCH / 2 + index * FEATURE_PITCH
    radius = PIN_RADIUS_START + index * PIN_RADIUS_STEP
    pin = s3d.at(s3d.cylinder("Pin", 2 * radius, PIN_TOTAL_HEIGHT - PLATE_THICKNESS), x=x, z=PLATE_THICKNESS)
    s3d.join(plate, pin)