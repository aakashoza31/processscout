import sand3d as s3d

TAB_WIDTH = 10.0
TAB_THICKNESS = 2.0
TAB_DEPTH = 8.0
CHAMFER_DISTANCE = 0.5

tab = s3d.extrude("Tab", s3d.rect(TAB_WIDTH, TAB_DEPTH, chamfer=CHAMFER_DISTANCE), TAB_THICKNESS)
tab = s3d.at(tab, z=0)