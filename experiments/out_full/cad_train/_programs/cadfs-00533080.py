import sand3d as s3d

BASE_LENGTH = 1508.37
UPPER_X = 761.88
UPPER_HEIGHT = 1027.45
LEFT_HEIGHT = 1040.75
EXTRUSION_OFFSET = 25.4
EXTRUSION_DEPTH = 508.0

profile = s3d.poly([
    ( -BASE_LENGTH / 2, 0.0),
    ( BASE_LENGTH / 2, 0.0),
    (UPPER_X - BASE_LENGTH / 2, UPPER_HEIGHT),
    (-BASE_LENGTH / 2, LEFT_HEIGHT),
])
body = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.transform(body, rx=90, y=-(EXTRUSION_OFFSET + EXTRUSION_DEPTH / 2), z=0)
