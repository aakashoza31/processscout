import sand3d as s3d

WIDTH = 50.8
THICKNESS = 6.35
HEIGHT = 195.8

RAW_HEIGHT = HEIGHT + 1
plate = s3d.extrude("plate", s3d.poly([(-WIDTH / 2, 0), (WIDTH / 2, 0), (WIDTH / 2, RAW_HEIGHT * 0.82), (WIDTH * 0.22, RAW_HEIGHT * 0.98), (WIDTH * 0.05, RAW_HEIGHT), (-WIDTH * 0.12, RAW_HEIGHT * 0.96), (-WIDTH / 2, RAW_HEIGHT * 0.82)], fillet=5), THICKNESS)
s3d.hole(plate, 12, on=[(-8, 20), (8, 32)])
s3d.transform(plate, rx=90)