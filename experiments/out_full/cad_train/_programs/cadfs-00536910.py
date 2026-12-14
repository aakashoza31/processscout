import sand3d as s3d

FLANGE_RADIUS = 9.0
BODY_RADIUS = 7.0
BORE_RADIUS = 2.5
FLANGE_HALF_HEIGHT = 5.25
BODY_HALF_HEIGHT = 4.25

SHOULDER_HEIGHT = FLANGE_HALF_HEIGHT - BODY_HALF_HEIGHT
BODY_HEIGHT = BODY_HALF_HEIGHT * 2
TOTAL_HEIGHT = FLANGE_HALF_HEIGHT * 2

bottom_shoulder = s3d.cone("bottom shoulder", FLANGE_RADIUS * 2, SHOULDER_HEIGHT, d2=BODY_RADIUS * 2)
body = s3d.at(s3d.cylinder("body", BODY_RADIUS * 2, BODY_HEIGHT), z=SHOULDER_HEIGHT)
top_shoulder = s3d.at(s3d.cone("top shoulder", BODY_RADIUS * 2, SHOULDER_HEIGHT, d2=FLANGE_RADIUS * 2), z=SHOULDER_HEIGHT + BODY_HEIGHT)
part = s3d.join(bottom_shoulder, body, top_shoulder)
s3d.hole(part, BORE_RADIUS * 2)