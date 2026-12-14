import sand3d as s3d
ARM_LENGTH = 80.0
ARM_OUTER_RADIUS = 30.0
ARM_INNER_RADIUS = 20.0
ARM_BASE_HEIGHT = 15.0
STEP_REDUCTION = 5.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 8.0
HOLE_SPACING = 20.0
HOLE_ROWS = 3
HOLE_COLS = 2
FILLET_RADIUS = 2.0

profile = [(ARM_INNER_RADIUS, 0), (ARM_OUTER_RADIUS, 0), (ARM_OUTER_RADIUS, ARM_BASE_HEIGHT), (ARM_OUTER_RADIUS - STEP_REDUCTION, ARM_BASE_HEIGHT), (ARM_OUTER_RADIUS - STEP_REDUCTION, ARM_LENGTH), (ARM_INNER_RADIUS, ARM_LENGTH)]
body = s3d.revolve("Arm", s3d.poly(profile, fillet=FILLET_RADIUS))
# The radial section is revolved about Z; hole frames face upward at the outer cylindrical surface.
holes = s3d.at(s3d.cylinder("blind-hole-tool", HOLE_DIAMETER, HOLE_DEPTH + 2), on=s3d.grid(HOLE_COLS, HOLE_ROWS, ARM_OUTER_RADIUS, HOLE_SPACING).move(z=(ARM_LENGTH - (HOLE_ROWS - 1) * HOLE_SPACING) / 2 + HOLE_DEPTH / 2))
s3d.cut(body, holes)