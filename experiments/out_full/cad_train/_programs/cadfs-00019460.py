import sand3d as s3d

STEP_WIDTH = 3.048
OUTER_WIDTH = 2 * STEP_WIDTH
UPPER_HEIGHT = 4.318
LOWER_DEPTH = 5.842
EXTRUSION_DEPTH = 25.4

profile = s3d.poly([
    (0, UPPER_HEIGHT + LOWER_DEPTH),
    (STEP_WIDTH, UPPER_HEIGHT + LOWER_DEPTH),
    (STEP_WIDTH, LOWER_DEPTH),
    (OUTER_WIDTH, LOWER_DEPTH),
    (OUTER_WIDTH, 0),
    (0, 0),
    (-OUTER_WIDTH, 0),
    (-OUTER_WIDTH, LOWER_DEPTH),
    (-STEP_WIDTH, LOWER_DEPTH),
    (-STEP_WIDTH, UPPER_HEIGHT + LOWER_DEPTH),
])
stepped_profile = s3d.extrude("SteppedProfile", profile, EXTRUSION_DEPTH, both=True)
s3d.at(stepped_profile, z=EXTRUSION_DEPTH / 2)