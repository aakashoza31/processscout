import sand3d as s3d

MAJOR_RADIUS = 26.43
MINOR_RADIUS = 17.49
HALF_SWEEP_LENGTH = 25.4
WAIST_HALF_WIDTH = 6.35
RADIAL_INSET = 3.175

lower = s3d.extrude("lower", s3d.ellipse(2 * MINOR_RADIUS, 2 * MAJOR_RADIUS), HALF_SWEEP_LENGTH - WAIST_HALF_WIDTH)
waist = s3d.at(s3d.extrude("waist", s3d.ellipse(2 * (MINOR_RADIUS - RADIAL_INSET), 2 * (MAJOR_RADIUS - RADIAL_INSET)), 2 * WAIST_HALF_WIDTH), z=HALF_SWEEP_LENGTH - WAIST_HALF_WIDTH)
upper = s3d.at(s3d.extrude("upper", s3d.ellipse(2 * MINOR_RADIUS, 2 * MAJOR_RADIUS), HALF_SWEEP_LENGTH - WAIST_HALF_WIDTH), z=HALF_SWEEP_LENGTH + WAIST_HALF_WIDTH)
body = s3d.join(lower, waist, upper)