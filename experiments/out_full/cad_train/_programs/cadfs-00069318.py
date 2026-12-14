import sand3d as s3d

HALF_LENGTH = 974.725
HALF_WIDTH = 22.225
DEPTH = 38.1

length = 2 * HALF_LENGTH
width = 2 * HALF_WIDTH
part = s3d.box("ExtrudedRectangle", length, width, DEPTH)
