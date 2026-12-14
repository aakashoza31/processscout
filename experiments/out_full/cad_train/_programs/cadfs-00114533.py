import sand3d as s3d

ROD_RADIUS = 1.19
ROD_LENGTH = 50.8
CUT_RADIUS = 1.27
CUT_DEPTH = 25.4

rod = s3d.cylinder("ExtrudedCylinder", ROD_RADIUS * 2, ROD_LENGTH)
cutter = s3d.extrude("RemovalTool", s3d.circle(CUT_RADIUS * 2), CUT_DEPTH, both=True)
cutter = s3d.at(cutter, rx=90)
s3d.cut(rod, cutter)