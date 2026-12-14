import sand3d as s3d

BOX_WIDTH = 2
BOX_DEPTH = 4
BOX_HEIGHT = 5
CHAMFER_SIZE = 0.5

block = s3d.extrude("ChamferedBlock", s3d.rect(BOX_WIDTH, BOX_HEIGHT, chamfer=CHAMFER_SIZE), BOX_DEPTH, on=s3d.Frame((0, -BOX_DEPTH / 2, BOX_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1)))