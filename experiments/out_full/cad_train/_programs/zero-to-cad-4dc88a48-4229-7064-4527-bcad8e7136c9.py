import sand3d as s3d
WIDTH = 60.0
DEPTH = 30.0
THICKNESS = 12.0
CHAMFER_DIST = 1.0
block = s3d.extrude("ChamferedBlock", s3d.rect(WIDTH, DEPTH), THICKNESS - CHAMFER_DIST)
top = s3d.extrude("top bevel", s3d.rect(WIDTH, DEPTH), CHAMFER_DIST, taper=45, on=block.face("top"))
s3d.join(block, top)