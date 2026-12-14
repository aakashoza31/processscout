import sand3d as s3d

MAIN_WIDTH = 60.62
MAIN_DEPTH = 35.54
MAIN_HEIGHT = 28.6
LEG_WIDTH = 25.03
LEG_DEPTH = 33.3
LEG_HEIGHT = 22.7
LEG_X = -16.55
LEG_Y = 0.0444

main = s3d.at(s3d.extrude("Main block", s3d.rect(MAIN_WIDTH, MAIN_DEPTH), MAIN_HEIGHT), z=LEG_HEIGHT)
leg = s3d.at(s3d.extrude("Lower block", s3d.rect(LEG_WIDTH, LEG_DEPTH), LEG_HEIGHT), x=LEG_X, y=LEG_Y)
