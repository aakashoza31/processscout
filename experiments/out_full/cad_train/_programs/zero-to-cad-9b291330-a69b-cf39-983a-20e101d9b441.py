import sand3d as s3d

OUTER_WIDTH = 40
OUTER_HEIGHT = 30
PART_LENGTH = 80
WALL_THICKNESS = 3
CHAMFER_DISTANCE = 2
CHANNEL_WIDTH = 10
CHANNEL_HEIGHT = 15
CHANNEL_DEPTH = WALL_THICKNESS
KNURL_WIDTH = 2
KNURL_PITCH = 5
KNURL_DEPTH = 1

INNER_WIDTH = OUTER_WIDTH - 2 * WALL_THICKNESS
INNER_HEIGHT = OUTER_HEIGHT - 2 * WALL_THICKNESS
INNER_LENGTH = PART_LENGTH - 2 * WALL_THICKNESS
INNER_CORNER_CUT = max(CHAMFER_DISTANCE - WALL_THICKNESS, 0)
KNURL_ROWS = int(INNER_WIDTH // KNURL_PITCH)
KNURL_COLS = int(INNER_HEIGHT // KNURL_PITCH)

outer = s3d.extrude("outer_shell", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, chamfer=CHAMFER_DISTANCE), PART_LENGTH)
inner = s3d.at(s3d.extrude("inner_void", s3d.rect(INNER_WIDTH, INNER_HEIGHT, chamfer=INNER_CORNER_CUT), INNER_LENGTH), z=WALL_THICKNESS)
s3d.cut(outer, inner)

channel_cutter = s3d.at(s3d.box("channel_cutter", CHANNEL_DEPTH + WALL_THICKNESS, CHANNEL_WIDTH, CHANNEL_HEIGHT), x=OUTER_WIDTH / 2 - CHANNEL_DEPTH / 2 + WALL_THICKNESS / 2, y=0, z=PART_LENGTH / 2 - CHANNEL_HEIGHT / 2)
s3d.cut(outer, channel_cutter)

knurls = s3d.box("knurls", KNURL_WIDTH, KNURL_WIDTH, KNURL_DEPTH + WALL_THICKNESS)
knurls = s3d.at(knurls, on=s3d.grid(KNURL_ROWS, KNURL_COLS, KNURL_PITCH, KNURL_PITCH).move(z=PART_LENGTH - (KNURL_DEPTH + WALL_THICKNESS) / 2))
s3d.cut(outer, knurls)

bottom_knurls = s3d.box("bottom_knurls", KNURL_WIDTH, KNURL_WIDTH, KNURL_DEPTH + WALL_THICKNESS)
bottom_knurls = s3d.at(bottom_knurls, on=s3d.grid(KNURL_ROWS, KNURL_COLS, KNURL_PITCH, KNURL_PITCH).move(z=(KNURL_DEPTH + WALL_THICKNESS) / 2))
s3d.cut(outer, bottom_knurls)

side_knurls = s3d.box("side_knurls", KNURL_WIDTH, KNURL_DEPTH + WALL_THICKNESS, KNURL_WIDTH)
side_frames = s3d.grid(KNURL_ROWS, KNURL_COLS, KNURL_PITCH, KNURL_PITCH).move(y=OUTER_HEIGHT / 2 - KNURL_DEPTH / 2, z=PART_LENGTH / 2)
side_knurls = s3d.at(side_knurls, on=side_frames)
s3d.cut(outer, side_knurls)

other_side_knurls = s3d.box("other_side_knurls", KNURL_WIDTH, KNURL_DEPTH + WALL_THICKNESS, KNURL_WIDTH)
other_side_frames = s3d.grid(KNURL_ROWS, KNURL_COLS, KNURL_PITCH, KNURL_PITCH).move(y=-OUTER_HEIGHT / 2 + KNURL_DEPTH / 2, z=PART_LENGTH / 2)
other_side_knurls = s3d.at(other_side_knurls, on=other_side_frames)
s3d.cut(outer, other_side_knurls)