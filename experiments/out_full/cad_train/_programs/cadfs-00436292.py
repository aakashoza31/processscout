import sand3d as s3d

HALF_BASE = 5486.4
BASE_Y = -2293.96
LOWER_Y = -274.66
TIP_X = 6166.43
APEX_Y = 4106.84
INNER_APEX_Y = 3832.18
EXTRUSION_DEPTH = 4754.88

profile = s3d.poly([(0, APEX_Y), (TIP_X, 0), (TIP_X, LOWER_Y), (0, INNER_APEX_Y), (-TIP_X, LOWER_Y), (-TIP_X, 0)])
shape = s3d.extrude("ExtrudedProfile", profile, 2 * EXTRUSION_DEPTH, both=True)
s3d.at(shape, y=-(APEX_Y + LOWER_Y) / 2)