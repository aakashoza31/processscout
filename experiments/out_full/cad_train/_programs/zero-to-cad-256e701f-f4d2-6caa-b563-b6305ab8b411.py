import sand3d as s3d

OUTER_DIA = 60.0
INNER_DIA = 50.0
LENGTH = 80.0
CHAMFER_LEN = 0.8
KNURL_W = 2.0
KNURL_H = 1.2
KNURL_COUNT = 12

sleeve = s3d.tube("Sleeve", OUTER_DIA, INNER_DIA, LENGTH)
s3d.chamfer(sleeve, CHAMFER_LEN, edges="top")
cutter = s3d.box("Knurl cutter", KNURL_W, KNURL_H, LENGTH + 2.0)
cutters = s3d.at(cutter, z=-1.0, on=s3d.ring(KNURL_COUNT, OUTER_DIA / 2 - KNURL_H / 2))
s3d.cut(sleeve, cutters)
