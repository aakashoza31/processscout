import sand3d as s3d

WIDTH = 80
DEPTH = 60
THICKNESS = 3
CENTER_HOLE = 26
CENTER_RIM = 29
SMALL_HOLE = 5
SMALL_COUNTERBORE = 7
EDGE_NOTCH = 4
SLOT_WIDTH = 3
SLOT_LENGTH = 10

plate = s3d.extrude("plate", s3d.rect(WIDTH, DEPTH), THICKNESS)
s3d.hole(plate, CENTER_HOLE, csk=(CENTER_RIM, 90))
s3d.hole(plate, SMALL_HOLE, on=[(-14, 20), (-14, -20)])
s3d.hole(plate, SMALL_HOLE, on=(-14, -20), cbore=(SMALL_COUNTERBORE, 0.8))
s3d.hole(plate, EDGE_NOTCH, on=[(40, 18), (40, -18)])
slot = s3d.box("key slot", SLOT_LENGTH, SLOT_WIDTH, THICKNESS)
s3d.at(slot, x=17, z=0)
s3d.cut(plate, slot)
s3d.chamfer(plate, 0.4, edges="top bottom")