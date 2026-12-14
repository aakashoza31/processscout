import sand3d as s3d

BODY_RADIUS = 12.7
BODY_DEPTH = 30.53
BODY_CENTER_X = -46.05
BODY_CENTER_Y = 11.89
HOLE_RADIUS = 2.54
HOLE_CENTER_X = -45.99
HOLE_CENTER_Z = 9.54
HOLE_DEPTH = 60.45

body = s3d.cylinder("Body", BODY_RADIUS * 2, BODY_DEPTH)
s3d.hole(body, HOLE_RADIUS * 2, on=s3d.Frame((HOLE_CENTER_X - BODY_CENTER_X, -BODY_CENTER_Y, HOLE_CENTER_Z), normal=(0, 1, 0)), depth=HOLE_DEPTH)
s3d.transform(body, x=0, y=0, z=0)
