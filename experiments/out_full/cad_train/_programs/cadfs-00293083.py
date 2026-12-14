import sand3d as s3d
BODY_HALF_WIDTH = 20.5
BODY_HALF_DEPTH = 10
BODY_LENGTH = 38
BOSS_X = 10.5
BOSS_RADIUS = 6
BOSS_HEIGHT = 2
PIN_RADIUS = 3
PIN_HEIGHT = 8
EAR_OUTER_X = 25.5
EAR_INNER_X = BODY_HALF_WIDTH
EAR_Y = 8.5
EAR_INNER_Y = 1
EAR_HOLE_Y = 4.75
EAR_HOLE_RADIUS = 1.6
EAR_Z_BELOW = 10
EAR_Z_ABOVE = 8
body = s3d.at(s3d.box("Part", 2 * BODY_HALF_WIDTH, 2 * BODY_HALF_DEPTH, BODY_LENGTH), x=2.5)
pad = s3d.at(s3d.cylinder("Pad", 2 * BOSS_RADIUS, BOSS_HEIGHT), x=BOSS_X + 2.5, z=BODY_LENGTH)
pin = s3d.at(s3d.cylinder("Pin", 2 * PIN_RADIUS, PIN_HEIGHT), x=BOSS_X + 2.5, z=BODY_LENGTH + BOSS_HEIGHT)
s3d.join(body, pad, pin)
ear = s3d.box("Mounting ear", EAR_OUTER_X - EAR_INNER_X, EAR_Y - EAR_INNER_Y, EAR_Z_BELOW + EAR_Z_ABOVE)
ear_x = -(EAR_OUTER_X + EAR_INNER_X) / 2 + 2.5
ear_z = BODY_LENGTH / 2 + (EAR_Z_ABOVE - EAR_Z_BELOW) / 2
ears = s3d.at(ear, x=ear_x, y=(EAR_INNER_Y + EAR_Y) / 2, z=ear_z)
other_ear = s3d.transform(s3d.copy(ears), mirror="y")
s3d.join(body, ears, other_ear)
hole_top = BODY_LENGTH / 2 + (EAR_Z_ABOVE - EAR_Z_BELOW) / 2 + (EAR_Z_BELOW + EAR_Z_ABOVE) / 2 + 1
s3d.hole(body, 2 * EAR_HOLE_RADIUS, depth=EAR_Z_BELOW + EAR_Z_ABOVE + 2, on=[s3d.Frame((ear_x, EAR_HOLE_Y, hole_top)), s3d.Frame((ear_x, -EAR_HOLE_Y, hole_top))])