import sand3d as s3d

LENGTH = 80
WIDTH = 40
THICKNESS = 10
CORNER_CUT = 6
HOLE_D = 3
NOTCH_D = 5

plate = s3d.extrude("plate", s3d.rect(LENGTH, WIDTH, chamfer=CORNER_CUT), THICKNESS)
s3d.hole(plate, HOLE_D, on=s3d.grid(2, 1, 20).move(x=-10))
notch = s3d.at(s3d.cylinder("notch_tool", NOTCH_D, WIDTH), y=WIDTH / 2, rx=90)
s3d.cut(plate, notch)