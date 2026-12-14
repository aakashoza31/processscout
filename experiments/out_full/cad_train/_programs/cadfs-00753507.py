import sand3d as s3d

HALF_WIDTH = 254
BOTTOM_Y = -914.4
TOP_Y = 914.4
SHOULDER_X = -25.4
SHOULDER_Y = 685.8
EXTRUSION_DEPTH = 1320.8

profile = s3d.poly([(-HALF_WIDTH, BOTTOM_Y), (HALF_WIDTH, BOTTOM_Y), (HALF_WIDTH, TOP_Y), (SHOULDER_X, TOP_Y), (-HALF_WIDTH, SHOULDER_Y)])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH, both=True)
s3d.at(part, z=EXTRUSION_DEPTH / 2)