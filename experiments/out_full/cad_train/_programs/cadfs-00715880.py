import sand3d as s3d

RAIL_LENGTH = 970.0
OUTER_WIDTH = 30.0
OUTER_HEIGHT = 20.0
WALL = 2.3
INNER_HEIGHT = 17.7
END_CUT_LENGTH = 35.0
NOTCH_OFFSET = 5.0
NOTCH_WIDTH = 2.4
NOTCH_HEIGHT = 1.0
NOTCH_SPACING = 25.2

rail = s3d.extrude("ChannelRail", s3d.poly([(-OUTER_WIDTH / 2, 0), (-OUTER_WIDTH / 2 + WALL, 0), (-OUTER_WIDTH / 2 + WALL, INNER_HEIGHT), (OUTER_WIDTH / 2 - WALL, INNER_HEIGHT), (OUTER_WIDTH / 2 - WALL, 0), (OUTER_WIDTH / 2, 0), (OUTER_WIDTH / 2, OUTER_HEIGHT), (-OUTER_WIDTH / 2, OUTER_HEIGHT)]), RAIL_LENGTH)
end_opening = s3d.extrude("EndTopRemoval", s3d.rect(OUTER_WIDTH, WALL), END_CUT_LENGTH)
end_opening = s3d.at(end_opening, y=OUTER_HEIGHT - WALL / 2)
rear_opening = s3d.at(s3d.copy(end_opening), z=RAIL_LENGTH - END_CUT_LENGTH)
s3d.cut(rail, end_opening, rear_opening)
notch_tool = s3d.extrude("SideNotch", s3d.rect(OUTER_WIDTH + WALL, NOTCH_HEIGHT), NOTCH_WIDTH)
notch_tool = s3d.at(notch_tool, y=NOTCH_HEIGHT / 2)
notches = s3d.at(notch_tool, on=[s3d.Frame((0, 0, NOTCH_OFFSET)), s3d.Frame((0, 0, NOTCH_OFFSET + NOTCH_SPACING)), s3d.Frame((0, 0, RAIL_LENGTH - NOTCH_OFFSET - NOTCH_SPACING)), s3d.Frame((0, 0, RAIL_LENGTH - NOTCH_OFFSET))])
s3d.cut(rail, notches)