import sand3d as s3d

LENGTH = 80.0
INLET_WIDTH = 40.0
INLET_HEIGHT = 30.0
OUTLET_RADIUS = 20.0
NUM_STEPS = 6

loft = s3d.loft(
    "Loft",
    s3d.at(s3d.rect(INLET_WIDTH, INLET_HEIGHT), on=s3d.Frame((0, 0, 0))),
    s3d.at(s3d.rect(INLET_WIDTH * (1 - 0.5 / NUM_STEPS), INLET_HEIGHT * (1 - 0.5 / NUM_STEPS)), on=s3d.Frame((0, 0, LENGTH / NUM_STEPS))),
    s3d.at(s3d.rect(INLET_WIDTH * (1 - 0.5 * 2 / NUM_STEPS), INLET_HEIGHT * (1 - 0.5 * 2 / NUM_STEPS)), on=s3d.Frame((0, 0, 2 * LENGTH / NUM_STEPS))),
    s3d.at(s3d.rect(INLET_WIDTH * (1 - 0.5 * 3 / NUM_STEPS), INLET_HEIGHT * (1 - 0.5 * 3 / NUM_STEPS)), on=s3d.Frame((0, 0, 3 * LENGTH / NUM_STEPS))),
    s3d.at(s3d.rect(INLET_WIDTH * (1 - 0.5 * 4 / NUM_STEPS), INLET_HEIGHT * (1 - 0.5 * 4 / NUM_STEPS)), on=s3d.Frame((0, 0, 4 * LENGTH / NUM_STEPS))),
    s3d.at(s3d.circle(2 * OUTLET_RADIUS), on=s3d.Frame((0, 0, 5 * LENGTH / NUM_STEPS))),
)