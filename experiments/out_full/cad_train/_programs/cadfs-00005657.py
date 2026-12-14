import sand3d as s3d
LENGTH = 711.2
WIDTH = 431.8
THICKNESS = 3.175
plate = s3d.extrude("ExtrudedSketch", s3d.rect(LENGTH, WIDTH), THICKNESS)
s3d.at(plate, x= -LENGTH / 2, y=WIDTH / 2)
