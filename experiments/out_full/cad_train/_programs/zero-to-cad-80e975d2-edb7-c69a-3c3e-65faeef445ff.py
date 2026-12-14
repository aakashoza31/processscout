import sand3d as s3d

BASE_LENGTH = 80.0
BASE_HEIGHT = 5.0
WEB_HEIGHT = 60.0
WEB_THICKNESS = 5.0
BASE_THICKNESS = 5.0
GUSSET_HEIGHT = WEB_HEIGHT / 2.0
GUSSET_THICKNESS = 5.0

bracket = s3d.extrude("Bracket", s3d.poly([(-BASE_LENGTH / 2, -BASE_HEIGHT / 2), (BASE_LENGTH / 2, -BASE_HEIGHT / 2), (BASE_LENGTH / 2, BASE_HEIGHT / 2), (BASE_LENGTH / 2 + WEB_THICKNESS, BASE_HEIGHT / 2), (BASE_LENGTH / 2 + WEB_THICKNESS, WEB_HEIGHT / 2), (BASE_LENGTH / 2, WEB_HEIGHT / 2), (-BASE_LENGTH / 2, WEB_HEIGHT / 2)]), BASE_THICKNESS)
gusset = s3d.extrude("Gusset", s3d.poly([(BASE_LENGTH / 2 - GUSSET_THICKNESS / 2, 0), (BASE_LENGTH / 2 + GUSSET_THICKNESS / 2, 0), (BASE_LENGTH / 2 - GUSSET_THICKNESS / 2, GUSSET_HEIGHT)]), BASE_THICKNESS)
gusset_mirror = s3d.transform(s3d.copy(gusset), mirror="y")
s3d.join(bracket, gusset, gusset_mirror)