import sand3d as s3d

BASE_LENGTH = 80
BASE_HEIGHT = 30
LIP_LENGTH = 20
LIP_EXTRA = 10
THICKNESS = 10

profile = s3d.poly([(-50, -20), (30, -20), (30, 10), (50, 10), (50, 20), (-50, 20)])
part = s3d.extrude("ExtrudedProfile", profile, THICKNESS)