import sand3d as s3d

OUTER_X = 100.0
OUTER_Y = 130.0
BASE_DEPTH = 26.0
EDGE_RADIUS = 13.0
CORNER_HOLE_DIAMETER = 5.0
END_BORE_DIAMETER = 15.0
END_BORE_OFFSET = 54.5
WALL_GAP = 4.0
OUTER_MARGIN_X = 10.0
OUTER_MARGIN_Y = 12.5

body = s3d.box("body", OUTER_X, OUTER_Y, BASE_DEPTH)
s3d.fillet(body, EDGE_RADIUS)

bay_x = OUTER_X / 2.0 - OUTER_MARGIN_X - WALL_GAP / 2.0
bay_y = OUTER_Y / 2.0 - OUTER_MARGIN_Y - WALL_GAP / 2.0
bay_cx = (WALL_GAP / 2.0 + OUTER_X / 2.0 - OUTER_MARGIN_X) / 2.0
bay_cy = (WALL_GAP / 2.0 + OUTER_Y / 2.0 - OUTER_MARGIN_Y) / 2.0
bay_tool = s3d.extrude("bay tool", s3d.rect(bay_x, bay_y), BASE_DEPTH + 20.0)
bay_tool = s3d.at(bay_tool, on=[s3d.Frame((bay_cx, bay_cy, -10.0)), s3d.Frame((-bay_cx, bay_cy, -10.0)), s3d.Frame((bay_cx, -bay_cy, -10.0)), s3d.Frame((-bay_cx, -bay_cy, -10.0))])
s3d.cut(body, bay_tool)

s3d.hole(body, CORNER_HOLE_DIAMETER, on=s3d.grid(2, 2, OUTER_X - 20.0, OUTER_Y - 50.0))
end_frames = [s3d.Frame((0, -END_BORE_OFFSET, BASE_DEPTH / 2.0), normal=(1, 0, 0)), s3d.Frame((0, END_BORE_OFFSET, BASE_DEPTH / 2.0), normal=(1, 0, 0))]
s3d.hole(body, END_BORE_DIAMETER, on=end_frames)