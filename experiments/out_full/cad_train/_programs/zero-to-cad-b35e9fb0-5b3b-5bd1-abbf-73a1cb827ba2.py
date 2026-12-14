import sand3d as s3d

LENGTH = 80
WIDTH = 30
THICKNESS = 10
HOLE_D = 2.5
HOLE_PITCH = 10
GROOVE_D = 5
END_INSET = 3
POCKET_W = 7
POCKET_D = 5
POCKET_DEPTH = 4
POCKET_SPACING = 11

plate = s3d.box("plate", LENGTH, WIDTH, THICKNESS)
s3d.hole(plate, HOLE_D, on=s3d.grid(6, 1, HOLE_PITCH))
channel = s3d.cylinder("channel_tool", GROOVE_D, WIDTH + 2)
frames = [s3d.Frame((-LENGTH / 2 + END_INSET, WIDTH / 2 + 1, THICKNESS)), s3d.Frame((LENGTH / 2 - END_INSET, WIDTH / 2 + 1, THICKNESS))]
channels = s3d.at(channel, rx=90, on=frames)
s3d.cut(plate, channels)
s3d.pocket(plate, s3d.rect(POCKET_W, POCKET_D), depth=POCKET_DEPTH, on=s3d.grid(2, 1, POCKET_SPACING))
