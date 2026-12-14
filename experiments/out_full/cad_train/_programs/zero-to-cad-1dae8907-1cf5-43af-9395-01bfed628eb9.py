import sand3d as s3d

HALF = 35
BLOCK_THICKNESS = 20
NOTCH_WIDTH = 10
NOTCH_DEPTH = 8

profile = s3d.poly([(-HALF, -HALF), (HALF, -HALF), (HALF, HALF), (-HALF + NOTCH_WIDTH, HALF), (-HALF + NOTCH_WIDTH, HALF - NOTCH_DEPTH), (-HALF, HALF - NOTCH_DEPTH)])
part = s3d.extrude("ExtrudedProfile", profile, BLOCK_THICKNESS)