import sand3d as s3d

WIDTH = 80
HEIGHT = WIDTH
LENGTH = 534.5313
WALL = 4

channel = s3d.extrude("L_channel", s3d.poly([(0, 0), (WIDTH, 0), (WIDTH, WALL), (WALL, WALL), (WALL, HEIGHT), (0, HEIGHT)]), LENGTH, both=True)
channel = s3d.transform(channel, x=-WIDTH / 2, rx=90)
