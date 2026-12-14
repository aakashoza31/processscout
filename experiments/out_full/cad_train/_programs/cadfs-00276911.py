import sand3d as s3d
DEPTH = 80.0
OUTER_HALF_WIDTH = 35.25
INNER_HALF_WIDTH = 30.25
OVERALL_HEIGHT = 67.0
SHOULDER_HEIGHT = 62.0
CORNER_RADIUS = 5.0
SLOT_CENTER_OFFSET = 17.5
SLOT_WIDTH = 20.47 - 14.53
SLOT_RADIUS = 2.0
SLOT_Y_MIN = 10.0
SLOT_Y_MAX = 60.0
CUT_BOTTOM = 60.0
CUT_TOP = 70.0
main = s3d.extrude("MainSolid", s3d.poly([(-OUTER_HALF_WIDTH, 0), (OUTER_HALF_WIDTH, 0), (OUTER_HALF_WIDTH, SHOULDER_HEIGHT), s3d.arc(center=(INNER_HALF_WIDTH, SHOULDER_HEIGHT), r=CORNER_RADIUS, start=0, end=90), ( -INNER_HALF_WIDTH, OVERALL_HEIGHT), s3d.arc(center=(-INNER_HALF_WIDTH, SHOULDER_HEIGHT), r=CORNER_RADIUS, start=90, end=180)]), DEPTH)
main = s3d.transform(main, x=0, y=DEPTH, z=0, rx=90)
slot_tool = s3d.extrude("SlotCutter", s3d.rect(SLOT_WIDTH, SLOT_Y_MAX - SLOT_Y_MIN, r=SLOT_RADIUS), CUT_TOP - CUT_BOTTOM)
slot_tool = s3d.at(slot_tool, x=-SLOT_CENTER_OFFSET, y=(SLOT_Y_MIN + SLOT_Y_MAX) / 2, z=CUT_BOTTOM)
slot_tool2 = s3d.at(s3d.copy(slot_tool), x=SLOT_CENTER_OFFSET)
s3d.cut(main, slot_tool, slot_tool2)