import sand3d as s3d

TOP_WIDTH = 10
BOTTOM_WIDTH = 3
PROFILE_DEPTH = 10
EXTRUSION_DEPTH = 100

profile = s3d.poly([(-TOP_WIDTH / 2, PROFILE_DEPTH / 2), (TOP_WIDTH / 2, PROFILE_DEPTH / 2), (BOTTOM_WIDTH / 2, -PROFILE_DEPTH / 2), (-BOTTOM_WIDTH / 2, -PROFILE_DEPTH / 2)])
prism = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)