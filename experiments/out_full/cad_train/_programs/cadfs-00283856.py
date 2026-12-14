import sand3d as s3d

HALF_WIDTH = 63.5
BOTTOM_Y = -12.7
SHOULDER_Y = -4.43
HALF_TOP_WIDTH = 21.11
TOP_Y = 12.7
DEPTH = 127

profile = s3d.poly([(-HALF_WIDTH, BOTTOM_Y), (HALF_WIDTH, BOTTOM_Y), (HALF_WIDTH, SHOULDER_Y), (HALF_TOP_WIDTH, TOP_Y), (-HALF_TOP_WIDTH, TOP_Y), (-HALF_WIDTH, SHOULDER_Y)])
part = s3d.extrude("Extruded profile", profile, DEPTH, both=True)