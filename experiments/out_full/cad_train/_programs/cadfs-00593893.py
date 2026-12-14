import sand3d as s3d

LENGTH = 202.9
DEPTH = 31.39
HEIGHT = 38.1
BAR_DEPTH = 18.0
STEP_LENGTH = 22.0
END_MARGIN = 31.0
STEP_DEPTH = DEPTH - BAR_DEPTH

bar = s3d.box("bar", LENGTH, BAR_DEPTH, HEIGHT)
step = s3d.at(s3d.box("rear_edge_step", STEP_LENGTH, STEP_DEPTH, HEIGHT), x=-LENGTH / 2 + END_MARGIN + STEP_LENGTH / 2, y=(BAR_DEPTH + STEP_DEPTH) / 2, z=0)
s3d.join(bar, step)
