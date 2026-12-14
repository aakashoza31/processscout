import sand3d as s3d
X_WIDTH = 63.5
Y_WIDTH = 63.5
BODY_DEPTH = 50.8
CUT_DEPTH = 25.4
CUT1_WIDTH = 12.7
CUT1_Y_LENGTH = 50.8
CUT2_WIDTH = 25.4
CUT2_Y_LENGTH = 25.4
body = s3d.box("Part", X_WIDTH, Y_WIDTH, BODY_DEPTH)
s3d.pocket(body, s3d.rect(CUT1_WIDTH, CUT1_Y_LENGTH), depth=CUT_DEPTH, on=body.face("top").move(x=-14.53, y=-6.35))
s3d.pocket(body, s3d.rect(CUT2_WIDTH, CUT2_Y_LENGTH), depth=CUT_DEPTH, on=body.face("top").move(x=19.05, y=13.43))