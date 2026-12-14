import sand3d as s3d

LENGTH = 150
WIDTH = 75
WALL = 5
CHANNEL_START = 10
CHANNEL_END = WIDTH / 2
THICKNESS = 10
POCKET_DEPTH = 8

tray = s3d.box("Tray", LENGTH, WIDTH, THICKNESS)
s3d.pocket(tray, s3d.rect(LENGTH - 2 * WALL, CHANNEL_END - CHANNEL_START), depth=POCKET_DEPTH, on=tray.face("top").move(y=(CHANNEL_START + CHANNEL_END) / 2 - WIDTH / 2))