import sand3d as s3d
import math

OUTER_DIAMETER = 111.0
INNER_DIAMETER = 71.5
PLATE_THICKNESS = 5.0
SLOT_LENGTH = 18.0
SLOT_WIDTH = 6.5
SLOT_CORNER_RADIUS = 3.0
SLOT_CENTER_RADIUS = (35.75 + 55.5) / 2
SLOT_ANGLE = math.degrees(math.atan2(25.07, 49.52))

plate = s3d.extrude("plate", s3d.circle(OUTER_DIAMETER), PLATE_THICKNESS)
s3d.hole(plate, INNER_DIAMETER)
slot = s3d.extrude("slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, r=SLOT_CORNER_RADIUS), PLATE_THICKNESS + 2)
slot = s3d.at(slot, x=SLOT_CENTER_RADIUS, z=-1)
slot_frames = [s3d.Frame().turn(rz=SLOT_ANGLE), s3d.Frame().turn(rz=SLOT_ANGLE + 180)]
s3d.cut(plate, s3d.at(slot, on=slot_frames))