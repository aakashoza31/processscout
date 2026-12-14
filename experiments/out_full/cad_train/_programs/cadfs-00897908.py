import sand3d as s3d

BASE_WIDTH = 10
BASE_LENGTH = 16
BASE_THICKNESS = 2
RAISED_HEIGHT = 2
CAP_INNER_X = 2
CAP_OUTER_X = 3
CAP_TIP_Y = 6
CAP_TOP_Y = 7
CAP_INNER_Y = 5

part = s3d.extrude("Part", s3d.rect(BASE_WIDTH, BASE_LENGTH), BASE_THICKNESS)
cap = s3d.poly([(CAP_INNER_X, CAP_TOP_Y), (CAP_OUTER_X, CAP_TIP_Y), (CAP_INNER_X, CAP_INNER_Y), (0, CAP_INNER_Y), (0, CAP_TOP_Y)])
raised = s3d.extrude("Raised", cap, RAISED_HEIGHT, on=part.face("top"))
raised_x = s3d.transform(s3d.copy(raised), mirror="x")
raised_y = s3d.transform(s3d.copy(raised), mirror="y")
raised_xy = s3d.transform(s3d.copy(raised_x), mirror="y")
s3d.join(part, raised, raised_x, raised_y, raised_xy)