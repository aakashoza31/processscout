import sand3d as s3d

WIDTH = 80.0
DEPTH = 60.0
THICKNESS = 5.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
RIB_SPACING = 8.0
CORNER_CHAMFER = 1.5
HOLE_DIAMETER = 4.0
SINK_DIAMETER = 6.5
SINK_DEPTH = 2.5
HOLE_ROWS = 2
HOLE_COLS = 4
HOLE_SPACING_X = 15.0
HOLE_SPACING_Y = 20.0
EDGE_MARGIN = 5.0

plate = s3d.box("Plate", WIDTH, DEPTH, THICKNESS)
s3d.chamfer(plate, CORNER_CHAMFER, edges="top")
side_count = int((DEPTH - 2 * EDGE_MARGIN + RIB_SPACING) // (RIB_WIDTH + RIB_SPACING))
end_count = int((WIDTH - 2 * EDGE_MARGIN + RIB_SPACING) // (RIB_WIDTH + RIB_SPACING))
side_frames = s3d.grid(1, side_count, 0, RIB_WIDTH + RIB_SPACING).move(y=-1)
end_frames = s3d.grid(end_count, 1, RIB_WIDTH + RIB_SPACING, 0).move(x=-4)
left_ribs = s3d.at(s3d.box("Left ribs", RIB_WIDTH, RIB_HEIGHT, THICKNESS), on=side_frames.move(x=-WIDTH / 2))
right_ribs = s3d.at(s3d.box("Right ribs", RIB_WIDTH, RIB_HEIGHT, THICKNESS), on=side_frames.move(x=WIDTH / 2))
bottom_ribs = s3d.at(s3d.box("Bottom ribs", RIB_WIDTH, RIB_HEIGHT, THICKNESS), on=end_frames.move(y=-DEPTH / 2))
top_ribs = s3d.at(s3d.box("Top ribs", RIB_WIDTH, RIB_HEIGHT, THICKNESS), on=end_frames.move(y=DEPTH / 2))
s3d.join(plate, left_ribs, right_ribs, bottom_ribs, top_ribs)

start_x = -WIDTH / 2 + EDGE_MARGIN + HOLE_SPACING_X / 2
start_y = -DEPTH / 2 + EDGE_MARGIN + HOLE_SPACING_Y / 2
hole_frames = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=start_x + (HOLE_COLS - 1) * HOLE_SPACING_X / 2, y=start_y + (HOLE_ROWS - 1) * HOLE_SPACING_Y / 2)
s3d.hole(plate, HOLE_DIAMETER, cbore=(SINK_DIAMETER, SINK_DEPTH), on=hole_frames)