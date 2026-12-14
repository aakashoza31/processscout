import sand3d as s3d

BASE_WIDTH = 12.7
MID_HEIGHT = 25.4
OFFSET = 6.35

profile = s3d.poly([(-6.35, -19.05), (6.35, -19.05), (6.35, 6.35), (12.7, 6.35), (12.7, 19.05), (-12.7, 19.05), (-12.7, 6.35), (-6.35, 6.35)])
part = s3d.extrude("ExtrudedProfile", profile, MID_HEIGHT + BASE_WIDTH)