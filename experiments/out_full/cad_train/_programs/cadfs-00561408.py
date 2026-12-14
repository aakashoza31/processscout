import sand3d as s3d

X_START = 15.13
X_END = 76.69
Y_START = 17.24
Y_END = 75.86
Y_STEP = 63.69
EXTRUSION_DEPTH = 25.4
BASE_WIDTH = X_END - X_START
BASE_HEIGHT = Y_END - Y_START
LOWER_STRIP_HEIGHT = Y_END - Y_STEP

main = s3d.box("Part", BASE_WIDTH, BASE_HEIGHT, EXTRUSION_DEPTH)
extension = s3d.box("Extension", BASE_WIDTH, LOWER_STRIP_HEIGHT, EXTRUSION_DEPTH)
main = s3d.at(main, y=(Y_START + Y_END) / 2 - (Y_START + Y_END) / 2, z=0)
extension = s3d.at(extension, y=(Y_STEP + Y_END) / 2 - (Y_START + Y_END) / 2, z=-EXTRUSION_DEPTH)
s3d.join(main, extension)