import sand3d as s3d

MAIN_WIDTH = 49.0
MAIN_LENGTH = 58.0
MAIN_HEIGHT = 20.0
UPPER_EXTENSION_LENGTH = 10.0
LOWER_EXTENSION_WIDTH = 20.0
LOWER_EXTENSION_LENGTH = 25.0
LOWER_EXTENSION_HEIGHT = 7.0
CORNER_RADIUS = 1.375

main = s3d.at(s3d.box("main body", MAIN_WIDTH, MAIN_LENGTH, MAIN_HEIGHT), y=20.0)
upper = s3d.at(s3d.box("upper extension", MAIN_WIDTH, UPPER_EXTENSION_LENGTH, MAIN_HEIGHT), y=54.0)
s3d.join(main, upper)
corners = s3d.at(s3d.cylinder("corner regions", CORNER_RADIUS * 2, MAIN_HEIGHT), on=s3d.grid(2, 2, MAIN_WIDTH, MAIN_LENGTH).move(y=20.0))
s3d.join(main, corners)
lower = s3d.at(s3d.box("lower extension", LOWER_EXTENSION_WIDTH, LOWER_EXTENSION_LENGTH, LOWER_EXTENSION_HEIGHT), y=-46.5, z=MAIN_HEIGHT-LOWER_EXTENSION_HEIGHT)
