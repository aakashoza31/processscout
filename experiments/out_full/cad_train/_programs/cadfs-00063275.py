import sand3d as s3d

OUTER_DIAMETER = 30.48
BORE_DIAMETER = 17.78
BODY_HEIGHT = 76.2
BORE_DEPTH = 12.7

body = s3d.cylinder("Cylinder", OUTER_DIAMETER, BODY_HEIGHT)
s3d.hole(body, BORE_DIAMETER, depth=BORE_DEPTH, on=body.face("top"))