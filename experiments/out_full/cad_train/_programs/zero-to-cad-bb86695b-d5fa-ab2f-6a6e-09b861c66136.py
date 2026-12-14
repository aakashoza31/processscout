import sand3d as s3d

WIDTH = 40
LENGTH = 104.6
THICKNESS = 5
HOLE_D = 8
TAB_WIDTH = 16
TAB_LENGTH = 12
BODY_END = LENGTH / 2 - TAB_LENGTH
NOSE_RADIUS = WIDTH / 2
BODY_START = -LENGTH / 2 + NOSE_RADIUS
BODY_LENGTH = BODY_END - BODY_START
BODY_CENTER = (BODY_END + BODY_START) / 2

body = s3d.at(s3d.extrude("body", s3d.rect(WIDTH, BODY_LENGTH), THICKNESS), y=BODY_CENTER)
nose = s3d.at(s3d.cylinder("nose", WIDTH, THICKNESS), y=BODY_START)
s3d.join(body, nose)
tab = s3d.at(s3d.extrude("tab", s3d.rect(TAB_WIDTH, TAB_LENGTH), THICKNESS), y=BODY_END + TAB_LENGTH / 2)
s3d.join(body, tab)
s3d.hole(body, HOLE_D)