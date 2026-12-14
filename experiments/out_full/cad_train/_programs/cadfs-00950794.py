import sand3d as s3d

WIDTH = 76.66
HEIGHT = 2 * 37.31
DEPTH = 55.71
CHAMFER_WIDTH = 5.08

block = s3d.box("ExtrudedChamferedBlock", WIDTH / 2, DEPTH / 2, HEIGHT / 2)