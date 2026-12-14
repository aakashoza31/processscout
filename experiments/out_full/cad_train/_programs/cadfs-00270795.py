import sand3d as s3d

SIDE = 76.2
CUT_SIDE = 25.4

body = s3d.box("Part", SIDE, SIDE, SIDE)
s3d.pocket(body, s3d.rect(CUT_SIDE, CUT_SIDE), depth=CUT_SIDE, on=body.face("top").move(x=SIDE / 2 - CUT_SIDE / 2, y=SIDE / 2 - CUT_SIDE / 2))