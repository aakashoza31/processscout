import sand3d as s3d

BODY_RADIUS = 22.5
BODY_DEPTH = 15
STEM_RADIUS = 5
STEM_DEPTH = 19
BORE_RADIUS = 1.5
BORE_DEPTH = 10

body = s3d.cylinder("SteppedCylinder", BODY_RADIUS * 2, BODY_DEPTH)
stem = s3d.at(s3d.cylinder("stem", STEM_RADIUS * 2, STEM_DEPTH), z=BODY_DEPTH)
s3d.join(body, stem)
s3d.hole(body, BORE_RADIUS * 2, depth=BORE_DEPTH, on=body.face("top"))