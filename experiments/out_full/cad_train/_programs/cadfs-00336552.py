import sand3d as s3d

MAIN_WIDTH = 47.6
MAIN_THICKNESS = 4.6
MAIN_DEPTH = 69.2
STRIP_WIDTH = 45.0
STRIP_THICKNESS = 1.0
STRIP_DEPTH = 59.6

main = s3d.at(s3d.box("Main extrusion", MAIN_WIDTH, MAIN_THICKNESS, MAIN_DEPTH), x=-0.1, y=0.5)
strip = s3d.at(s3d.box("Bottom extrusion", STRIP_WIDTH, STRIP_THICKNESS, STRIP_DEPTH), x=1.4, y=-2.3)