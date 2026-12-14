import sand3d as s3d
OUTER_WIDTH = 101.6
OUTER_LENGTH = 177.8
OUTER_HEIGHT = 50.8
END_OFFSET = 25.4
TROUGH_RADIUS = 38.1
MOUTH_RADIUS = 44.45
MOUTH_DEPTH = 3.81
part = s3d.box("TroughBody", OUTER_WIDTH, OUTER_LENGTH, OUTER_HEIGHT)
main_tool = s3d.extrude("MainTroughCutter", s3d.circle(2 * TROUGH_RADIUS), OUTER_LENGTH - END_OFFSET, on=s3d.Frame((0, -OUTER_LENGTH / 2 + END_OFFSET, OUTER_HEIGHT), normal=(0, 1, 0)))
s3d.cut(part, main_tool)
entry_tool = s3d.extrude("EntryTroughCutter", s3d.circle(2 * MOUTH_RADIUS), MOUTH_DEPTH, on=s3d.Frame((0, -OUTER_LENGTH / 2, OUTER_HEIGHT), normal=(0, 1, 0)))
s3d.cut(part, entry_tool)