import sand3d as s3d

BODY_X = 80
BODY_Y = 60
BODY_Z = 30
STEM_X = 6
STEM_Y = 6
STEM_Z = 20

body = s3d.box("body", BODY_X, BODY_Y, BODY_Z)
stem = s3d.at(s3d.box("stem", STEM_X, STEM_Y, STEM_Z), z=-STEM_Z)
s3d.join(body, stem)
