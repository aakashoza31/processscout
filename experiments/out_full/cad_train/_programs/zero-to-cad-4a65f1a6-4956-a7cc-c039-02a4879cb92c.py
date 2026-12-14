import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 5.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
CHAMFER_SIZE = 0.8
SLOT_WIDTH = 12.0
SLOT_LENGTH = 40.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 20.0
RIB_OFFSET = 10.0
RIB_SPACING = 15.0
GUSSET_DIAMETER = 15
CUTTER_EXTRA_DEPTH = 0.2

RIB_DIAGONAL_LENGTH = math.sqrt(RIB_OFFSET**2 + (RIB_HEIGHT / 2)**2)
RIB_DIAGONAL_ANGLE = math.degrees(math.atan2(RIB_HEIGHT / 2, RIB_OFFSET))


def rib(x, y):
    vertical = s3d.at(s3d.box("vertical rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT / 2), x=x, y=y)
    diagonal = s3d.box("sloping rib", RIB_WIDTH, RIB_THICKNESS, RIB_DIAGONAL_LENGTH)
    diagonal = s3d.transform(diagonal, x=x + RIB_OFFSET / 2 - math.sin(math.radians(RIB_DIAGONAL_ANGLE)) * RIB_DIAGONAL_LENGTH / 2, y=y, z=RIB_HEIGHT * 3 / 4 - math.cos(math.radians(RIB_DIAGONAL_ANGLE)) * RIB_DIAGONAL_LENGTH / 2, ry=RIB_DIAGONAL_ANGLE)
    return s3d.join(vertical, diagonal)

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
plate = s3d.cut(plate, s3d.at(s3d.box("slot cutter", SLOT_LENGTH, SLOT_WIDTH, PLATE_THICKNESS + CUTTER_EXTRA_DEPTH), z=-CUTTER_EXTRA_DEPTH / 2))
ribs = [rib(-PLATE_LENGTH / 2 + RIB_SPACING, -PLATE_WIDTH / 2 + RIB_SPACING), rib(-PLATE_LENGTH / 2 + RIB_SPACING, PLATE_WIDTH / 2 - RIB_SPACING), rib(PLATE_LENGTH / 2 - RIB_SPACING, -PLATE_WIDTH / 2 + RIB_SPACING), rib(PLATE_LENGTH / 2 - RIB_SPACING, PLATE_WIDTH / 2 - RIB_SPACING)]
plate = s3d.join(plate, ribs)
plate = s3d.chamfer(plate, CHAMFER_SIZE, angle=1)