import sand3d as s3d

PART_WIDTH = 25.4
PART_THICKNESS = 19.05
PART_LENGTH = 1104.9
NOTCH_WIDTH = 6.35
NOTCH_HEIGHT = 19.05
NOTCH_PITCH = 133.35
NOTCH_COUNT = 8

part = s3d.extrude("ParametricPart", s3d.poly([
    (PART_WIDTH / 2, 0),
    (PART_WIDTH / 2, PART_LENGTH),
    (-PART_WIDTH / 2, PART_LENGTH),
    (-NOTCH_WIDTH, 1085.85),
    (-PART_WIDTH / 2, 952.5),
    (-NOTCH_WIDTH, 933.45),
    (-PART_WIDTH / 2, 819.15),
    (-NOTCH_WIDTH, 800.1),
    (-PART_WIDTH / 2, 685.8),
    (-NOTCH_WIDTH, 666.75),
    (-PART_WIDTH / 2, 552.45),
    (-NOTCH_WIDTH, 533.4),
    (-PART_WIDTH / 2, 419.1),
    (-NOTCH_WIDTH, 400.05),
    (-PART_WIDTH / 2, 285.75),
    (-NOTCH_WIDTH, 266.7),
    (-PART_WIDTH / 2, 152.4),
    (-NOTCH_WIDTH, 133.35),
    (-PART_WIDTH / 2, 19.05),
    (-NOTCH_WIDTH, 0),
    (NOTCH_WIDTH, 0),
]), PART_THICKNESS, on=s3d.Frame((0, -PART_THICKNESS / 2, 0), normal=(0, 1, 0), up=(0, 0, 1)))