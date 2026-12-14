import sand3d as s3d

RAIL_WIDTH = 4.0
RAIL_LENGTH = 210.0
BASE_DEPTH = 2.0
RAISED_WIDTH = 2.0
RAISED_DEPTH = 2.0
END_FEATURE_DEPTH = 1.5
END_LOWER_HEIGHT = 1.0
END_UPPER_HEIGHT = 4.0
RELIEF_HEIGHT = 1.3
RELIEF_DEPTH = 2.0

rail = s3d.extrude("rail", s3d.rect(RAIL_WIDTH, RAIL_LENGTH), BASE_DEPTH)
raised = s3d.at(s3d.extrude("raised rail", s3d.rect(RAISED_WIDTH, RAIL_LENGTH), RAISED_DEPTH), x=-RAIL_WIDTH / 4, z=BASE_DEPTH)
s3d.join(rail, raised)
lower = s3d.at(s3d.extrude("end lower", s3d.rect(RAIL_WIDTH, END_FEATURE_DEPTH), END_LOWER_HEIGHT), y=-RAIL_LENGTH / 2 + END_FEATURE_DEPTH / 2)
s3d.join(rail, lower)
upper = s3d.at(s3d.extrude("end upper", s3d.rect(RAISED_WIDTH, END_FEATURE_DEPTH), END_UPPER_HEIGHT - END_LOWER_HEIGHT), x=-RAIL_WIDTH / 4, y=-RAIL_LENGTH / 2 + END_FEATURE_DEPTH / 2, z=END_LOWER_HEIGHT)
s3d.join(rail, upper)
s3d.pocket(rail, s3d.rect(RAIL_WIDTH, RELIEF_DEPTH), depth=RELIEF_HEIGHT, on=rail.face("top").move(y=RAIL_LENGTH / 2 - RELIEF_DEPTH / 2))