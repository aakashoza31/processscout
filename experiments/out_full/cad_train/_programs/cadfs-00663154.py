import sand3d as s3d

SIDE = 33.0
EXTRUSION_DEPTH = 700.0 - 8.0
EXTRUSION_OFFSET = 25.0
CUT_CENTER_X = (346.0 + 313.0) / 2.0

rod = s3d.at(s3d.cylinder("mesh", SIDE, EXTRUSION_DEPTH), x=EXTRUSION_OFFSET - EXTRUSION_DEPTH / 2.0, y=0, z=SIDE / 2.0, ry=90)
s3d.split(rod, s3d.Frame((CUT_CENTER_X, 0, SIDE / 2.0), normal=(1, -1, 0)), keep="below")