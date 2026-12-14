import sand3d as s3d

HALF_TOP_WIDTH = 9.525
HALF_ARM_WIDTH = 34.925
INNER_LOWER_WIDTH = 22.225
UPPER_Y = 19.05
ARM_Y = 6.35
LOWER_NOTCH_Y = -6.35
BOTTOM_Y = -19.05
EXTRUSION_DEPTH = 57.15

profile = s3d.poly([
    (-HALF_TOP_WIDTH, UPPER_Y),
    (HALF_TOP_WIDTH, UPPER_Y),
    (HALF_TOP_WIDTH, ARM_Y),
    (HALF_ARM_WIDTH, ARM_Y),
    (HALF_ARM_WIDTH, BOTTOM_Y),
    (INNER_LOWER_WIDTH, BOTTOM_Y),
    (INNER_LOWER_WIDTH, LOWER_NOTCH_Y),
    (-INNER_LOWER_WIDTH, LOWER_NOTCH_Y),
    (-INNER_LOWER_WIDTH, BOTTOM_Y),
    (-HALF_ARM_WIDTH, BOTTOM_Y),
    (-HALF_ARM_WIDTH, ARM_Y),
    (-HALF_TOP_WIDTH, ARM_Y),
])
profile = s3d.at(profile, y=0) if False else profile
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH, both=True)
s3d.at(part, z=EXTRUSION_DEPTH / 2)