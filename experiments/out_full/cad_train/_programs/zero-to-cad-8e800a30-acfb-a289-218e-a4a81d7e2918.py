import sand3d as s3d

WIDTH = 40
PLATE_DEPTH = 30
TAB_DIAMETER = 16
THICKNESS = 6
HOLE_DIAMETER = 4
CSK_DIAMETER = 6
BEVEL = 0.8

plate = s3d.extrude("plate", s3d.rect(WIDTH, PLATE_DEPTH), THICKNESS)
tab = s3d.at(s3d.extrude("tab", s3d.circle(TAB_DIAMETER), THICKNESS), y=PLATE_DEPTH / 2)
s3d.chamfer(plate, BEVEL, edges="top")
s3d.chamfer(tab, BEVEL, edges="top")
s3d.join(plate, tab)
s3d.hole(plate, HOLE_DIAMETER, csk=(CSK_DIAMETER, 90))