import sand3d as s3d

BASE_LENGTH = 1835
TOP_OFFSET = 1425
HEIGHT = 710
THICKNESS = 4

profile = s3d.poly([(-BASE_LENGTH / 2, 0), (BASE_LENGTH / 2, 0), (TOP_OFFSET - BASE_LENGTH / 2, HEIGHT), (-BASE_LENGTH / 2, HEIGHT)])
plate = s3d.extrude("ExtrudedProfile", profile, THICKNESS)