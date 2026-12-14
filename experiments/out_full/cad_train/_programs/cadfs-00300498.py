import sand3d as s3d

HALF_LENGTH = 67.38
HALF_HEIGHT = 30
BODY_DEPTH = 40
END_CUT_WIDTH = 25
RIGHT_CUT_LOWER = 5
LEFT_CUT_LOWER = -5
LEFT_CUT_DEPTH = 25

body = s3d.extrude("Body", s3d.rect(2 * HALF_LENGTH, 2 * HALF_HEIGHT), BODY_DEPTH)
right_profile = s3d.rect(END_CUT_WIDTH, HALF_HEIGHT - RIGHT_CUT_LOWER)
right = s3d.at(s3d.extrude("RightCut", right_profile, BODY_DEPTH + 2), x=HALF_LENGTH - END_CUT_WIDTH / 2, y=(RIGHT_CUT_LOWER + HALF_HEIGHT) / 2, z=-1)
s3d.cut(body, right)
left_profile = s3d.rect(END_CUT_WIDTH, HALF_HEIGHT - LEFT_CUT_LOWER)
left = s3d.at(s3d.extrude("LeftCut", left_profile, LEFT_CUT_DEPTH + 2), x=-HALF_LENGTH + END_CUT_WIDTH / 2, y=(LEFT_CUT_LOWER + HALF_HEIGHT) / 2, z=BODY_DEPTH - LEFT_CUT_DEPTH - 1)
s3d.cut(body, left)