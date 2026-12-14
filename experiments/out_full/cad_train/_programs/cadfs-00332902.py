import sand3d as s3d

HALF_WIDTH = 533.4
HALF_THICKNESS = 9.525
OVERALL_HEIGHT = 368.3
REDUCED_HEIGHT = 317.5
LEFT_EDGE = -152.4
RIGHT_EDGE = 152.4
PITCH = 50.8
HUMP_RADIUS = 1.016
HUMP_PEAK = 1.016
LEFT_STEP = -132.33
RIGHT_STEP = 132.334

# The lower plate carries both shoulders; the raised central web completes the taller middle.
base_profile = s3d.rect(RIGHT_EDGE - LEFT_EDGE, 2 * HALF_THICKNESS)
plate = s3d.extrude("parametric_plate", base_profile, REDUCED_HEIGHT)
upper_profile = s3d.rect(RIGHT_STEP - LEFT_STEP, 2 * HALF_THICKNESS)
upper = s3d.at(s3d.extrude("central_web", upper_profile, OVERALL_HEIGHT - REDUCED_HEIGHT), x=(LEFT_STEP + RIGHT_STEP) / 2, z=REDUCED_HEIGHT)
s3d.join(plate, upper)
