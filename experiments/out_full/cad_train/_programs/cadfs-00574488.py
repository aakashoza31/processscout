import sand3d as s3d

OUTER_WIDTH = 150
INNER_WIDTH = 75
MAIN_DEPTH = 2500
EXTENSION_DEPTH = 90
OFFSET = 25

main = s3d.at(s3d.box("main", OUTER_WIDTH, OUTER_WIDTH, MAIN_DEPTH), z=0)
extension = s3d.at(s3d.box("extension", INNER_WIDTH, INNER_WIDTH, EXTENSION_DEPTH), z=MAIN_DEPTH)
s3d.join(main, extension)