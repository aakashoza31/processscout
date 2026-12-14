import sand3d as s3d

X_LEFT = -56.896
X_STEP = 19.304
X_RIGHT = 60.452
Y_LOWER = -12.7
Y_SHOULDER = 31.496
Y_MID = 38.1
Y_TOP = 50.8
OFFSET = 25.4
MAIN_DEPTH_ADD = 19.304
MAIN_DEPTH_SUB = 15.748
LOWER_DEPTH = 35.052
HOLE_DIAMETER = 19.05
HOLE_X = -24.892
HOLE_Y = 18.796

z_main_low = OFFSET - MAIN_DEPTH_SUB
z_main_high = OFFSET + MAIN_DEPTH_ADD
z_lower_high = OFFSET + LOWER_DEPTH
body = s3d.extrude("MainBody", s3d.poly([(X_LEFT, 0), (X_RIGHT, 0), (X_RIGHT, Y_SHOULDER), (X_STEP, Y_SHOULDER), (X_STEP, Y_MID), (X_LEFT, Y_MID)]), z_main_high - z_main_low)
s3d.at(body, z=z_main_low)
upper = s3d.at(s3d.extrude("UpperExtension", s3d.rect(X_STEP - X_LEFT, Y_TOP - Y_MID), OFFSET - z_main_low), x=(X_LEFT + X_STEP) / 2, y=(Y_MID + Y_TOP) / 2, z=z_main_low)
lower = s3d.at(s3d.extrude("LowerExtension", s3d.rect(X_RIGHT, -Y_LOWER), z_lower_high - OFFSET), x=X_RIGHT / 2, y=Y_LOWER / 2, z=OFFSET)
s3d.join(body, upper, lower)
s3d.hole(body, HOLE_DIAMETER, depth=z_lower_high + z_main_high, on=(HOLE_X, HOLE_Y))
s3d.transform(body, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_LOWER + Y_TOP) / 2, z=-z_main_low)