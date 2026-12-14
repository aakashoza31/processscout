import sand3d as s3d

SMALL_RADIUS = 2.36
LARGE_RADIUS = 3.97
SMALL_LENGTH = 50.0
LARGE_LENGTH = 80.0
CUT_DEPTH = 4.7625
SLOT_NEGATIVE_OUTER_X = -4.16
SLOT_POSITIVE_OUTER_X = 4.81
SLOT_INNER_Y = 2.36
SLOT_OUTER_Y = 3.84

body = s3d.cylinder("large_body", 2 * LARGE_RADIUS, LARGE_LENGTH)
upper = s3d.at(s3d.cylinder("small_body", 2 * SMALL_RADIUS, SMALL_LENGTH), z=LARGE_LENGTH)
s3d.join(body, upper)
positive_tool = s3d.at(s3d.extrude("positive_slot", s3d.rect(SLOT_POSITIVE_OUTER_X, SLOT_OUTER_Y - SLOT_INNER_Y), 2 * CUT_DEPTH), x=SLOT_POSITIVE_OUTER_X / 2, y=(SLOT_OUTER_Y + SLOT_INNER_Y) / 2, z=LARGE_LENGTH - CUT_DEPTH)
negative_tool = s3d.at(s3d.extrude("negative_slot", s3d.rect(-SLOT_NEGATIVE_OUTER_X, SLOT_OUTER_Y - SLOT_INNER_Y), 2 * CUT_DEPTH), x=SLOT_NEGATIVE_OUTER_X / 2, y=-(SLOT_OUTER_Y + SLOT_INNER_Y) / 2, z=LARGE_LENGTH - CUT_DEPTH)
s3d.cut(body, positive_tool, negative_tool)