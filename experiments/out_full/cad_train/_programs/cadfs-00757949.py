import sand3d as s3d

COLLAR_RADIUS = 45
BODY_RADIUS = 44
COLLAR_HEIGHT = 20
BODY_HEIGHT = 90

collar = s3d.cylinder("collar", COLLAR_RADIUS * 2, COLLAR_HEIGHT)
body = s3d.at(s3d.cylinder("body", BODY_RADIUS * 2, BODY_HEIGHT), z=COLLAR_HEIGHT)
s3d.join(collar, body)