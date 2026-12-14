import sand3d as s3d

WIDTH = 100
HEIGHT = 32
TAB_WIDTH = 4.8
TAB_BOTTOM = 11
TAB_HEIGHT = 10
DEPTH = 4.8

plate = s3d.extrude("ExtrudedPlate", s3d.poly([
    (-47.6, -16),
    (52.4, -16),
    (52.4, 16),
    (-47.6, 16),
    (-47.6, 5),
    (-52.4, 5),
    (-52.4, -5),
    (-47.6, -5),
]), DEPTH)