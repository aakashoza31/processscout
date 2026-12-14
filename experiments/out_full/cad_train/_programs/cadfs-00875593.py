import sand3d as s3d

WIDTH = 87.77
HEIGHT = 270.9
DEPTH = 55.88
RECESS_DEPTH = 1.016
RECESS_HEIGHT = 117.61
RECESS_WIDTH = 55.88

body = s3d.box("Body", WIDTH, HEIGHT, DEPTH)
recess = s3d.box("recess", RECESS_DEPTH, RECESS_HEIGHT, RECESS_WIDTH)
recess = s3d.at(recess, x=WIDTH / 2 - RECESS_DEPTH / 2, y=(-36.79 + 80.81) / 2 - (-175.87 + 95.03) / 2)
other_recess = s3d.transform(s3d.copy(recess), mirror="x")
s3d.cut(body, recess, other_recess)