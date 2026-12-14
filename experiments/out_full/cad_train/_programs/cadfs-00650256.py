import sand3d as s3d

WIDTH = 16.4
LENGTH = 25.4
THICKNESS = 11.3
NOTCH_X = 5.1
NOTCH_LENGTH = 11.3

part = s3d.extrude("L-shaped solid", s3d.poly([(-WIDTH / 2, -LENGTH / 2), (-WIDTH / 2 + NOTCH_X, -LENGTH / 2), (-WIDTH / 2 + NOTCH_X, -LENGTH / 2 + NOTCH_LENGTH), (WIDTH / 2, -LENGTH / 2 + NOTCH_LENGTH), (WIDTH / 2, LENGTH / 2), (-WIDTH / 2, LENGTH / 2)]), THICKNESS)
s3d.fillet(part, 1.0, edges="all")