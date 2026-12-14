import sand3d as s3d

SIDE_LENGTH = 495.0
BODY_HEIGHT = 385.0
FILLET_RADIUS = 40.0
CUT_RADIUS = 100.0
CUT_TRANSITION_HEIGHT = 100.0

body = s3d.extrude("RoundedBody", s3d.rect(SIDE_LENGTH, SIDE_LENGTH), BODY_HEIGHT)
s3d.fillet(body, FILLET_RADIUS, edges="all")
lower_cut = s3d.at(s3d.cone("Lower conical recess", CUT_RADIUS * 2, CUT_TRANSITION_HEIGHT, d2=0), x=SIDE_LENGTH / 2, y=SIDE_LENGTH / 2)
upper_cut = s3d.at(s3d.cone("Upper conical recess", 0, CUT_TRANSITION_HEIGHT, d2=CUT_RADIUS * 2), x=SIDE_LENGTH / 2, y=SIDE_LENGTH / 2, z=BODY_HEIGHT - CUT_TRANSITION_HEIGHT)
s3d.cut(body, lower_cut, upper_cut)