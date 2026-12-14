import sand3d as s3d

LEFT_X = -38.36
RIGHT_X = 21.64
LOWER_LEFT_X = -18.36
EXTENSION_LEFT_X = 1.64
LOWER_Y = 0
MIDDLE_Y = 20
EXTENSION_START_Y = 10
UPPER_Y = 40
BASE_DEPTH = 40
EXTENSION_DEPTH = 20
EXTENSION_LENGTH = 10

body = s3d.extrude("main_body", s3d.poly([(-30, 0), (-10, 0), (-10, 20), (30, 20), (30, 40), (-30, 40)]), BASE_DEPTH)
extension = s3d.box("added_extrusion", 20, EXTENSION_LENGTH, 10)
extension = s3d.at(extension, x=20, y=15, z=0)
s3d.join(body, extension)
body = s3d.at(body, x=-0, y=-20)
