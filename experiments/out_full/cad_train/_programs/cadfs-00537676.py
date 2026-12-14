import sand3d as s3d

PART_WIDTH = 76.2
MAIN_HEIGHT = 101.6
EXTENSION_HEIGHT = 50.8
MAIN_DEPTH = 50.8
EXTENSION_DEPTH = 25.4

main = s3d.at(s3d.box("Main extrusion", PART_WIDTH, MAIN_HEIGHT, MAIN_DEPTH), y=25.4)
extension = s3d.at(s3d.extrude("Lower extension", s3d.poly([(-12.7, -25.4), (12.7, -25.4), (PART_WIDTH / 2, -76.2), (-PART_WIDTH / 2, -76.2)]), EXTENSION_DEPTH), z=MAIN_DEPTH / 2)
part = s3d.join(main, extension)