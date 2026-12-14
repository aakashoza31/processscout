import sand3d as s3d
OUTER_WIDTH = 135.89
OUTER_HEIGHT = 38.1
INNER_WIDTH = 121.92
INNER_HEIGHT = 24.13
BACK_WIDTH = 96.52
BACK_HEIGHT = 17.272
FRAME_DEPTH = 21.59
BACK_DEPTH = 5.08
BRIDGE_SIZE = 1.0

frame = s3d.extrude("Frame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), FRAME_DEPTH)
opening = s3d.extrude("Opening", s3d.rect(INNER_WIDTH, INNER_HEIGHT), FRAME_DEPTH)
s3d.cut(frame, opening)
back = s3d.extrude("Back plate", s3d.rect(BACK_WIDTH, BACK_HEIGHT), BACK_DEPTH)
bridges = s3d.at(s3d.extrude("Bridge", s3d.rect(BRIDGE_SIZE, BRIDGE_SIZE), BACK_DEPTH), on=s3d.grid(2, 2, INNER_WIDTH - BRIDGE_SIZE, INNER_HEIGHT - BRIDGE_SIZE))
s3d.join(frame, back, bridges)