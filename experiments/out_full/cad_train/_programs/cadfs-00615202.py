import sand3d as s3d

BASE_WIDTH = 399.288
EXTENSION_WIDTH = 30.22
HEIGHT = 157.48
BASE_DEPTH = 15.24
LEFT_EXTENSION_DEPTH = 9.906
RIGHT_DETAIL_DEPTH = 10.16
RIGHT_DETAIL_WIDTH = 30.22

# Centre the full outline: the base is offset right by half the extension width.
base = s3d.box("Mesh", BASE_WIDTH, HEIGHT, BASE_DEPTH)
base = s3d.at(base, x=EXTENSION_WIDTH / 2)
left = s3d.box("LeftExtension", EXTENSION_WIDTH, HEIGHT, LEFT_EXTENSION_DEPTH)
left = s3d.at(left, x=-(BASE_WIDTH + EXTENSION_WIDTH) / 2 + EXTENSION_WIDTH / 2)
s3d.join(base, left)
