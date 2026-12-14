import sand3d as s3d

SMALL_RADIUS = 20.0
LARGE_RADIUS = 40.0
DOME_HEIGHT = 30.0
PLATE_THICKNESS = 5.0
NUM_STEPS = 6
STEP_HEIGHT = DOME_HEIGHT / NUM_STEPS
CHAMFER_DIST = 1.0
HOLE_DIAMETER = 5.0
HOLE_COUNT = 6
HOLE_PATTERN_RADIUS = LARGE_RADIUS - 5.0

def section(radius, height):
    profile = s3d.poly([(-radius * 0.6, -radius * 0.3), (radius * 0.6, -radius * 0.3), (radius * 0.6, 0), (radius * 0.3, radius * 0.15), (radius * 0.3, radius * 0.3), (-radius * 0.6, radius * 0.3)])
    return s3d.at(profile, z=height)

loft = s3d.loft("Loft", section(SMALL_RADIUS, 0), section(SMALL_RADIUS + (LARGE_RADIUS - SMALL_RADIUS) / NUM_STEPS, STEP_HEIGHT), section(SMALL_RADIUS + (LARGE_RADIUS - SMALL_RADIUS) * 2 / NUM_STEPS, 2 * STEP_HEIGHT), section(SMALL_RADIUS + (LARGE_RADIUS - SMALL_RADIUS) * 3 / NUM_STEPS, 3 * STEP_HEIGHT), section(SMALL_RADIUS + (LARGE_RADIUS - SMALL_RADIUS) * 4 / NUM_STEPS, 4 * STEP_HEIGHT), section(SMALL_RADIUS + (LARGE_RADIUS - SMALL_RADIUS) * 5 / NUM_STEPS, 5 * STEP_HEIGHT), section(LARGE_RADIUS, DOME_HEIGHT))
plate = s3d.at(s3d.extrude("Plate", s3d.rect(2 * LARGE_RADIUS, 2 * LARGE_RADIUS, chamfer=CHAMFER_DIST), PLATE_THICKNESS), z=DOME_HEIGHT)
s3d.join(plate, loft)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_PATTERN_RADIUS).move(z=DOME_HEIGHT + PLATE_THICKNESS), depth=DOME_HEIGHT + PLATE_THICKNESS + STEP_HEIGHT)