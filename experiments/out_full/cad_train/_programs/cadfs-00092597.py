import sand3d as s3d

LOWER_WIDTH = 60.0
LOWER_HEIGHT = 20.0
UPPER_WIDTH = 20.0
UPPER_HEIGHT = 20.0
EXTRUSION_DEPTH = 20.0

profile = s3d.poly([(-30, -20), (30, -20), (30, 0), (10, 0), (10, 20), (-10, 20), (-10, 0), (-30, 0)])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)