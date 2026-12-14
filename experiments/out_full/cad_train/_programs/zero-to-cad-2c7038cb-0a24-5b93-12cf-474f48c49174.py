import sand3d as s3d

KNUCKLE_LENGTH = 80.0
BASE_DIAMETER = 50.0
TOP_DIAMETER = 30.0
STEP_COUNT = 8
STEP_HEIGHT = KNUCKLE_LENGTH / STEP_COUNT
EXPANSION_FACTOR = 1.12
FLANGE_DIAMETER = 60.0
FLANGE_THICKNESS = 8.0
BOLT_HOLE_DIAMETER = 5.0
BOLT_PATTERN_RADIUS = 22.0
BOLT_COUNT = 4
BORE_DIAMETER = 12.0
CHAMFER_DISTANCE = 2.0

def step_frustum(index, lower_diameter, upper_diameter):
    return s3d.at(s3d.cone("knuckle_step", lower_diameter, STEP_HEIGHT, d2=upper_diameter), z=FLANGE_THICKNESS + index * STEP_HEIGHT)

step_four_diameter = BASE_DIAMETER * EXPANSION_FACTOR ** (STEP_COUNT // 2)
knuckle = step_frustum(0, BASE_DIAMETER, BASE_DIAMETER * EXPANSION_FACTOR)
knuckle = s3d.join(knuckle, step_frustum(1, BASE_DIAMETER * EXPANSION_FACTOR, BASE_DIAMETER * EXPANSION_FACTOR ** 2))
knuckle = s3d.join(knuckle, step_frustum(2, BASE_DIAMETER * EXPANSION_FACTOR ** 2, BASE_DIAMETER * EXPANSION_FACTOR ** 3))
knuckle = s3d.join(knuckle, step_frustum(3, BASE_DIAMETER * EXPANSION_FACTOR ** 3, step_four_diameter))
knuckle = s3d.join(knuckle, step_frustum(4, step_four_diameter, step_four_diameter + (TOP_DIAMETER - step_four_diameter) / 4))
knuckle = s3d.join(knuckle, step_frustum(5, step_four_diameter + (TOP_DIAMETER - step_four_diameter) / 4, step_four_diameter + (TOP_DIAMETER - step_four_diameter) / 2))
knuckle = s3d.join(knuckle, step_frustum(6, step_four_diameter + (TOP_DIAMETER - step_four_diameter) / 2, step_four_diameter + 3 * (TOP_DIAMETER - step_four_diameter) / 4))
knuckle = s3d.join(knuckle, step_frustum(7, step_four_diameter + 3 * (TOP_DIAMETER - step_four_diameter) / 4, TOP_DIAMETER))
flange = s3d.cylinder("flange", FLANGE_DIAMETER, FLANGE_THICKNESS)
knuckle = s3d.join(knuckle, flange)
s3d.hole(knuckle, BORE_DIAMETER, depth=KNUCKLE_LENGTH, on=s3d.Frame((0, 0, FLANGE_THICKNESS + KNUCKLE_LENGTH)))
s3d.hole(knuckle, BOLT_HOLE_DIAMETER, on=s3d.ring(BOLT_COUNT, BOLT_PATTERN_RADIUS), depth=FLANGE_THICKNESS)
s3d.chamfer(knuckle, CHAMFER_DISTANCE, edges="top")