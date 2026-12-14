import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 42.0
PLATE_THICKNESS = 5.0
END_WIDTH = 10.0
END_EXTENSION = 5.0
HOLE_RADIUS = 2.0
HOLE_SPACING = 6.0
HOLE_COUNT = 3
EDGE_RADIUS = 1.0

body = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
left_end = s3d.at(s3d.box("left end", END_WIDTH, PLATE_HEIGHT + 2 * END_EXTENSION, PLATE_THICKNESS), x=-(PLATE_WIDTH - END_WIDTH) / 2)
right_end = s3d.at(s3d.box("right end", END_WIDTH, PLATE_HEIGHT + 2 * END_EXTENSION, PLATE_THICKNESS), x=(PLATE_WIDTH - END_WIDTH) / 2)
s3d.join(body, left_end, right_end)
s3d.fillet(body, EDGE_RADIUS, edges="all")
s3d.hole(body, 2 * HOLE_RADIUS, on=s3d.grid(2, HOLE_COUNT, PLATE_WIDTH - END_WIDTH, HOLE_SPACING))
