import sand3d as s3d
import math

HALF_WIDTH = 25.0
BOTTOM_Y = -20.0
TOP_Y = 20.0
ARC_MID_Y = 24.62
PLATE_THICKNESS = 1.0
ENGRAVING_DEPTH = 0.2

ARC_CENTER_Y = (ARC_MID_Y * ARC_MID_Y - HALF_WIDTH * HALF_WIDTH - TOP_Y * TOP_Y) / (2.0 * (ARC_MID_Y - TOP_Y))
ARC_RADIUS = math.sqrt(HALF_WIDTH * HALF_WIDTH + (TOP_Y - ARC_CENTER_Y) ** 2)
RIGHT_ANGLE = math.degrees(math.atan2(TOP_Y - ARC_CENTER_Y, HALF_WIDTH))
LEFT_ANGLE = math.degrees(math.atan2(TOP_Y - ARC_CENTER_Y, -HALF_WIDTH))

plate = s3d.extrude("CurvedPlate", s3d.poly([(-HALF_WIDTH, BOTTOM_Y), (HALF_WIDTH, BOTTOM_Y), (HALF_WIDTH, TOP_Y), s3d.arc(center=(0, ARC_CENTER_Y), r=ARC_RADIUS, start=RIGHT_ANGLE, end=LEFT_ANGLE)]), PLATE_THICKNESS)
engraving = s3d.at(s3d.extrude("Engraving", s3d.text("Glenn Piddidardaly", 4.0), ENGRAVING_DEPTH), z=PLATE_THICKNESS - ENGRAVING_DEPTH)
s3d.cut(plate, engraving)