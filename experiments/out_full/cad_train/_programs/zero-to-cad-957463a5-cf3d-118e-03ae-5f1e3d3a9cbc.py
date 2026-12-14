import sand3d as s3d
import math

BOX_WIDTH = 10
BOX_DEPTH = 10
BOX_HEIGHT = 10
CHAMFER_BASE = 8.0
CHAMFER_ANGLE = 30

chamfer = CHAMFER_BASE * math.tan(math.radians(CHAMFER_ANGLE))
profile = [(-BOX_WIDTH / 2, -BOX_DEPTH / 2), (BOX_WIDTH / 2 - chamfer, -BOX_DEPTH / 2), (BOX_WIDTH / 2, -BOX_DEPTH / 2 + chamfer), (BOX_WIDTH / 2, BOX_DEPTH / 2 - chamfer), (BOX_WIDTH / 2 - chamfer, BOX_DEPTH / 2), (-BOX_WIDTH / 2, BOX_DEPTH / 2)]
box = s3d.extrude("ChamferedBox", s3d.poly(profile), BOX_HEIGHT)
s3d.at(box, z=0)