import sand3d as s3d

X_LEFT = -56.79
X_LEFT_INNER = -44.09
X_MID_RIGHT = 32.11
X_RIGHT_INNER = 44.81
Y_LOWER_STEP = 17.74
Y_MID = 38.1
Y_TOP = 63.5
Y_LEFT_LOWER = 27.64
EXTRUSION_DEPTH = 63.5
BOSS_WIDTH = 19.05
BOSS_Y0 = 12.7
BOSS_Y1 = 19.05
BOSS_Z0 = 12.7
BOSS_Z1 = 50.8

profile = s3d.poly([
    (X_LEFT, Y_LEFT_LOWER),
    (X_LEFT, 0.0),
    (X_LEFT_INNER, 0.0),
    (X_LEFT_INNER, Y_LOWER_STEP),
    (X_MID_RIGHT, Y_LOWER_STEP),
    (X_MID_RIGHT, 0.0),
    (X_RIGHT_INNER, 0.0),
    (X_RIGHT_INNER, Y_MID),
    (19.41, Y_MID),
    (19.41, Y_TOP),
    (-31.39, Y_TOP),
    (-31.39, Y_MID),
    (X_LEFT, Y_MID),
])
main = s3d.extrude("MainProfile", profile, EXTRUSION_DEPTH)
boss = s3d.at(s3d.box("SideExtrusion", BOSS_WIDTH, BOSS_Y1 - BOSS_Y0, BOSS_Z1 - BOSS_Z0), x=X_RIGHT_INNER + BOSS_WIDTH / 2, y=(BOSS_Y0 + BOSS_Y1) / 2, z=BOSS_Z0)
s3d.join(main, boss)