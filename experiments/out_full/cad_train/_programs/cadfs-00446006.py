import sand3d as s3d

WIDTH = 56.39
THICKNESS = 6.35
HEIGHT = 55.14

outline = s3d.poly([(0, 0), (-WIDTH * 0.18, HEIGHT * 0.16), (-WIDTH * 0.40, HEIGHT * 0.38), (-WIDTH * 0.50, HEIGHT * 0.62), (-WIDTH * 0.48, HEIGHT * 0.75), (-WIDTH * 0.40, HEIGHT * 0.90), (-WIDTH * 0.27, HEIGHT), (-WIDTH * 0.15, HEIGHT * 0.98), (0, HEIGHT * 0.76), (WIDTH * 0.15, HEIGHT * 0.98), (WIDTH * 0.27, HEIGHT), (WIDTH * 0.40, HEIGHT * 0.90), (WIDTH * 0.48, HEIGHT * 0.75), (WIDTH * 0.50, HEIGHT * 0.62), (WIDTH * 0.40, HEIGHT * 0.38), (WIDTH * 0.18, HEIGHT * 0.16)], fillet=1)
plate = s3d.extrude("heart", outline, THICKNESS)
plate = s3d.at(plate, rx=90, y=THICKNESS)