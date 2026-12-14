import sand3d as s3d

WIDTH = 80.0
LENGTH = 60.0
THICKNESS = 8.0
SLOT_W = 12.0
SLOT_H = 40.0
TOP_CORNER_SETBACK = 10.0

plate = s3d.extrude("Plate", s3d.poly([(-WIDTH / 2, -LENGTH / 2), (WIDTH / 2, -LENGTH / 2), (WIDTH / 2, LENGTH / 2 - TOP_CORNER_SETBACK), (0, LENGTH / 2), (-WIDTH / 2, LENGTH / 2 - TOP_CORNER_SETBACK)]), THICKNESS)
s3d.pocket(plate, s3d.rect(SLOT_W, SLOT_H), depth=THICKNESS)