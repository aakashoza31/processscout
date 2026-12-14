import sand3d as s3d
SIDE_LENGTH = 76.2
EXTRUSION_DEPTH = 50.8
CHAMFER_WIDTH = 5.08
base = s3d.extrude("ChamferedSolid", s3d.rect(SIDE_LENGTH, SIDE_LENGTH), EXTRUSION_DEPTH - CHAMFER_WIDTH, on=s3d.Frame((0, 0, 0)))
top = s3d.extrude("top chamfer", s3d.rect(SIDE_LENGTH, SIDE_LENGTH), CHAMFER_WIDTH, taper=45, on=base.face("top"))
s3d.join(base, top)
s3d.at(base, z=0)