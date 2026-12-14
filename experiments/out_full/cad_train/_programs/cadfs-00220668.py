import sand3d as s3d

HALF_WIDTH = 57.15
HALF_LENGTH = 2413
TIP_OFFSET = 2527.3
EXTRUSION_DEPTH = 2133.6

profile = s3d.poly([(-HALF_WIDTH, -HALF_LENGTH), (-HALF_WIDTH, HALF_LENGTH), (HALF_WIDTH, TIP_OFFSET), (HALF_WIDTH, -TIP_OFFSET)])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH, both=True)
s3d.at(part, z=EXTRUSION_DEPTH / 2)