import sand3d as s3d

BOX_W = 38.1
BOX_D = 38.1
BOX_H = 38.1
WEDGE_X = 38.1
WEDGE_Y_START = -18.98
WEDGE_Y_END = 3.17
WEDGE_Y_BACK = -19.13
WEDGE_Z_START = 12.5
WEDGE_Z_END = 37.9

block = s3d.at(s3d.box("block", BOX_W, BOX_D, BOX_H), x=-11.09)
profile = s3d.poly([(WEDGE_Y_START, WEDGE_Z_START), (0, WEDGE_Z_END), (WEDGE_Y_BACK, WEDGE_Z_END)])
wedge = s3d.at(s3d.extrude("wedge", profile, WEDGE_X), x=-7.96, rx=90, rz=90)
s3d.join(block, wedge)
