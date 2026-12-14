import sand3d as s3d
import math
WIDTH = 60.0
HEIGHT = 30.0
THICKNESS = 8.0
TOP_RADIUS = 10.0
FILLET_RADIUS = 2.0
HOLE_OFFSET = 15.0
HOLE_DIAMETER = 5.0
CSK_DIAMETER = 9.0
CSK_ANGLE = 82.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 12.0
SLOT_DEPTH = 4.0
SLOT_OFFSET = 2.0
RIB_WIDTH = 4.0
RIB_LENGTH = 20.0
RIB_HEIGHT = 2.0
RIB_OFFSET_X = 30.0
RIB_OFFSET_Y = 10.0
ARC_CENTER_Y = HEIGHT - TOP_RADIUS
ARC_RADIUS = math.sqrt((WIDTH / 2) ** 2 + TOP_RADIUS ** 2)
Y_SHIFT = -(ARC_CENTER_Y + ARC_RADIUS) / 2
START_ANGLE = math.degrees(math.atan2(TOP_RADIUS, WIDTH / 2))
END_ANGLE = math.degrees(math.atan2(TOP_RADIUS, -WIDTH / 2))
plate = s3d.extrude("Part", s3d.poly([(-WIDTH / 2, Y_SHIFT), (WIDTH / 2, Y_SHIFT), (WIDTH / 2, ARC_CENTER_Y + Y_SHIFT), s3d.arc(center=(0, ARC_CENTER_Y + Y_SHIFT), r=ARC_RADIUS, start=START_ANGLE, end=END_ANGLE)]), THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="top")
s3d.hole(plate, HOLE_DIAMETER, on=plate.face("top").move(x=-HOLE_OFFSET, y=HEIGHT / 2 + Y_SHIFT), csk=(CSK_DIAMETER, CSK_ANGLE))
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), x=0, y=RIB_OFFSET_Y + Y_SHIFT, z=THICKNESS)
s3d.join(plate, rib)