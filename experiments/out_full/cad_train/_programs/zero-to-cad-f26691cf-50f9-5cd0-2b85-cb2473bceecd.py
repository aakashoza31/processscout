import sand3d as s3d

TAB_WIDTH = 12.0
TAB_DEPTH = 6.0
TAB_HEIGHT = 5.0
TAB_THICKNESS = 4.0
CHAMFER = 2.0
CENTER_OFFSET = 40.0

tab = s3d.extrude("ChamferedTab", s3d.rect(TAB_WIDTH, TAB_DEPTH, chamfer=CHAMFER), TAB_HEIGHT)