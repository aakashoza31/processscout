import sand3d as s3d

WIDTH = 6000
LENGTH = 6000
TAB_DIAMETER = 1020
THICKNESS = 25
NOTCH_WIDTH = 1000
NOTCH_LENGTH = 1800
CORNER_RADIUS = 510

plate = s3d.extrude("sheet", s3d.rect(WIDTH, LENGTH), THICKNESS)
tab = s3d.at(s3d.cylinder("tab", TAB_DIAMETER, THICKNESS), x=2490, y=-3000)
s3d.join(plate, tab)
notch = s3d.extrude("notch", s3d.poly([(900, 3000), (1900, 3000), (1900, 1700), (2300, 1300), (3000, 1300), (3000, 300), (1900, 300), (900, 1300)], fillet=350), THICKNESS)
s3d.cut(plate, notch)