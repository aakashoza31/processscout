import sand3d as s3d

MOLD_LENGTH = 80.0
MOLD_WIDTH = 50.0
MOLD_HEIGHT = 15.0
RUNNER_LENGTH = 60.0
RUNNER_WIDTH = 10.0
RUNNER_DEPTH = 4.0
CURVE_HEIGHT = 6.0
EXIT_CHAMFER = 1.0
INLET_HOLE_DIA = 6.0
INLET_OFFSET = 8.0
DRAIN_HOLE_DIA = 3.0
DRAIN_SPACING = 15.0

mold = s3d.box("Mold", MOLD_LENGTH, MOLD_WIDTH, MOLD_HEIGHT)
channel_profile = s3d.poly([
    (-RUNNER_LENGTH / 2, -RUNNER_WIDTH / 2),
    (RUNNER_LENGTH / 2, -RUNNER_WIDTH / 2),
    (RUNNER_LENGTH / 2, RUNNER_WIDTH / 2),
    s3d.arc(through=(0, CURVE_HEIGHT), to=(-RUNNER_LENGTH, 0)),
])
channel = s3d.extrude("Runner channel", channel_profile, RUNNER_DEPTH)
channel = s3d.at(channel, z=MOLD_HEIGHT - RUNNER_DEPTH)
s3d.cut(mold, channel)
inlet_x = -RUNNER_LENGTH / 2 - INLET_OFFSET + INLET_HOLE_DIA / 2
s3d.hole(mold, INLET_HOLE_DIA, on=(inlet_x, 0))
drain_count = int((RUNNER_LENGTH - 2 * INLET_OFFSET) / DRAIN_SPACING)
drains = s3d.grid(drain_count - 1, 1, DRAIN_SPACING).move(x=-RUNNER_LENGTH / 2 + INLET_OFFSET + DRAIN_SPACING)
s3d.hole(mold, DRAIN_HOLE_DIA, on=drains)