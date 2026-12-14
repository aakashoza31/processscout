import sand3d as s3d

LEFT_X = -41.94
RIGHT_X = -10.19
UPPER_STEP_X = -22.89
PROFILE_HEIGHT = 31.75
LOWER_HEIGHT = 12.7
EXTRUSION_DEPTH = 38.1
CUT_LEFT_X = -25.4
CUT_RIGHT_X = -12.7
CUT_BOTTOM_Y = 25.4
CUT_DEPTH = 25.4

X_CENTER = (LEFT_X + RIGHT_X) / 2
PROFILE = [(LEFT_X - X_CENTER, 0), (RIGHT_X - X_CENTER, 0), (RIGHT_X - X_CENTER, PROFILE_HEIGHT), (UPPER_STEP_X - X_CENTER, PROFILE_HEIGHT), (UPPER_STEP_X - X_CENTER, LOWER_HEIGHT), (LEFT_X - X_CENTER, LOWER_HEIGHT)]
body = s3d.extrude("ParametricSolid", s3d.poly(PROFILE), EXTRUSION_DEPTH)
pocket_width = CUT_RIGHT_X - CUT_LEFT_X
pocket_height = PROFILE_HEIGHT - CUT_BOTTOM_Y
pocket = s3d.at(s3d.extrude("PocketTool", s3d.rect(pocket_width, pocket_height), CUT_DEPTH), x=(CUT_LEFT_X + CUT_RIGHT_X) / 2 - X_CENTER, y=CUT_BOTTOM_Y + pocket_height / 2)
s3d.cut(body, pocket)