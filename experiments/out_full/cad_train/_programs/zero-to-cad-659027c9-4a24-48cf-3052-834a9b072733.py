import sand3d as s3d
import math

PART_WIDTH = 70
PART_HEIGHT = 50
THICKNESS = 4
HEX_FLAT = 12
VENT_SLOT_LENGTH = 15
VENT_SLOT_WIDTH = 3
VENT_OFFSET_RADIUS = 20
SPRING_RELIEF_RADIUS = 5
SPRING_RELIEF_OFFSET = 10
MOUNT_HOLE_DIAMETER = 4
MOUNT_HOLE_SPACING = 30
CHAMFER_DIST = 0.5
RIB_WIDTH = 4
RIB_SPACING = 12

plate = s3d.box("part", PART_WIDTH, PART_HEIGHT, THICKNESS)
s3d.chamfer(plate, CHAMFER_DIST, angle=30)
hex_opening = s3d.extrude("hex opening", s3d.polygon(6, HEX_FLAT / math.sqrt(3)), THICKNESS + 2, on=s3d.Frame((0, 0, -1)))
s3d.cut(plate, hex_opening)
vent_tool = s3d.extrude("vent slot", s3d.rect(VENT_SLOT_LENGTH, VENT_SLOT_WIDTH), THICKNESS + 2, on=s3d.Frame((0, 0, -1)))
s3d.cut(plate, s3d.at(vent_tool, on=s3d.ring(3, VENT_OFFSET_RADIUS)))
s3d.pocket(plate, s3d.rect(RIB_WIDTH, RIB_WIDTH), depth=THICKNESS / 2, on=s3d.grid(4, 3, RIB_SPACING, RIB_SPACING, on=plate.face("bottom")))
s3d.hole(plate, SPRING_RELIEF_RADIUS * 2, on=(SPRING_RELIEF_OFFSET, 0))
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=(-5, 15))