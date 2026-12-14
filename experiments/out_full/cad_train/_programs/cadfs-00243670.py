import sand3d as s3d

OUTER_RADIUS = 50.8
WALL_INNER_RADIUS = 48.0
CUP_HEIGHT = 100.0
BOTTOM_THICKNESS = 25.4
SIDE_BORE_RADIUS = 20.0
SIDE_PIPE_RADIUS = 25.0
SIDE_PIPE_LENGTH = 50.8
SIDE_PIPE_START = OUTER_RADIUS - SIDE_PIPE_LENGTH * 0.35
SIDE_PIPE_END = OUTER_RADIUS + SIDE_PIPE_LENGTH

cup = s3d.at(s3d.cylinder("cup", OUTER_RADIUS * 2, CUP_HEIGHT), z=0)
s3d.pocket(cup, s3d.circle(WALL_INNER_RADIUS * 2), depth=CUP_HEIGHT - BOTTOM_THICKNESS, on=cup.face("top"))
pipe_depth = SIDE_PIPE_END - SIDE_PIPE_START
pipe = s3d.at(s3d.cylinder("side branch", SIDE_PIPE_RADIUS * 2, pipe_depth), x=SIDE_PIPE_START, z=CUP_HEIGHT / 2, ry=90)
s3d.join(cup, pipe)
bore_depth = SIDE_PIPE_END + 2 * SIDE_PIPE_LENGTH
bore = s3d.at(s3d.cylinder("side bore", SIDE_BORE_RADIUS * 2, bore_depth), x=-SIDE_PIPE_LENGTH, z=CUP_HEIGHT / 2, ry=90)
s3d.cut(cup, bore)
s3d.transform(cup, x=-((SIDE_PIPE_END - OUTER_RADIUS) / 2))