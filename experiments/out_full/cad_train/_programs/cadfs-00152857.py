import sand3d as s3d

SIDE = 36.322
LOWER_THICKNESS = 0.794
STEP_INSET = 0.4445
UPPER_THICKNESS = LOWER_THICKNESS

upper_side = SIDE - 2 * STEP_INSET
plate = s3d.extrude("lower", s3d.rect(SIDE, SIDE), LOWER_THICKNESS)
upper = s3d.at(s3d.extrude("upper", s3d.rect(upper_side, upper_side), UPPER_THICKNESS), z=LOWER_THICKNESS)
s3d.join(plate, upper)