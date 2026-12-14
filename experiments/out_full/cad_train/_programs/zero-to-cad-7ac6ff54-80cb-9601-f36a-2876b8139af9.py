import sand3d as s3d

WIDTH = 80
DEPTH = 55
THICKNESS = 12

plate = s3d.extrude("plate", s3d.rect(WIDTH, DEPTH), THICKNESS)
notch = s3d.extrude("notch", s3d.rect(18, 18), THICKNESS)
notch = s3d.at(notch, x=0, y=DEPTH / 2 - 9)
s3d.cut(plate, notch)
slot = s3d.extrude("slot", s3d.rect(9, 23, r=1), THICKNESS)
slot = s3d.at(slot, x=5, y=0)
s3d.cut(plate, slot)
s3d.hole(plate, 6, on=[(25, -18), (25, 18)])