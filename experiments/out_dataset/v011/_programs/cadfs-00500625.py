import sand3d as s3d

BASE_A_X = 144.03
BASE_A_Y = 51.16
BASE_B_X = -27.71
BASE_B_Y = -150.32
BASE_C_X = -116.33
BASE_C_Y = 99.16
APEX_X = 124.99
APEX_Y = 64.03
LOFT_HEIGHT = 152.4

X_CENTER = (BASE_A_X + BASE_B_X) / 2
Y_CENTER = (BASE_B_Y + BASE_C_Y) / 2
base = s3d.poly([(BASE_A_X - X_CENTER, BASE_A_Y - Y_CENTER), (BASE_B_X - X_CENTER, BASE_B_Y - Y_CENTER), (BASE_C_X - X_CENTER, BASE_C_Y - Y_CENTER)])
base_section = s3d.at(base, z=0)
tip_section = s3d.at(s3d.circle(0.01), x=APEX_X - X_CENTER, y=APEX_Y - Y_CENTER, z=LOFT_HEIGHT)
solid = s3d.loft("Loft", base_section, tip_section)