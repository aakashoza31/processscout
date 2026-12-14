import sand3d as s3d

LENGTH = 80
WIDTH = 30
HEIGHT = 10
TOOTH_WIDTH = 4
TOOTH_PROJECTION = 3
TOOTH_HEIGHT = 2

plate = s3d.box("plate", LENGTH, WIDTH, HEIGHT)
teeth = [s3d.at(s3d.box("tooth", TOOTH_WIDTH, TOOTH_PROJECTION, TOOTH_HEIGHT), x=x, y=WIDTH / 2 + TOOTH_PROJECTION / 2, z=1) for x in (-34, -27, -20, 8, 15, 22, 29)]
s3d.join(plate, teeth)