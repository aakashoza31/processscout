import sand3d as s3d

BASE_WIDTH = 70.0
BASE_HEIGHT = 30.0
BASE_THICKNESS = 6.0
LATCH_ARM_LENGTH = 30.0
LATCH_ARM_WIDTH = 12.0
FILLET_RADIUS = 1.5
CHAMFER_SIZE = 1.0
PIN_HOLE_DIAMETER = 4.0
SPRING_SLOT_WIDTH = 8.0
SPRING_SLOT_HEIGHT = 20.0
NUM_SPRING_NOTCHES = 5
SPRING_NOTCH_WIDTH = 1.0
SPRING_NOTCH_DEPTH = 1.5

part = s3d.extrude("latch", s3d.poly([
    (-34, -15), (34, -15), (35, -14), (35, 3), (63.5, 3),
    s3d.arc(center=(63.5, 4.5), r=1.5, start=270, end=360),
    (65, 10.5),
    s3d.arc(center=(63.5, 10.5), r=1.5, start=0, end=90),
    (35, 12), (35, 15), (-35, 15), (-35, -14)
]), BASE_THICKNESS)
s3d.hole(part, PIN_HOLE_DIAMETER, on=(50, 9))
slot = s3d.box("spring_slot", SPRING_SLOT_WIDTH, SPRING_SLOT_HEIGHT, BASE_THICKNESS + BASE_THICKNESS)
s3d.cut(part, s3d.at(slot, z=-BASE_THICKNESS / 2))