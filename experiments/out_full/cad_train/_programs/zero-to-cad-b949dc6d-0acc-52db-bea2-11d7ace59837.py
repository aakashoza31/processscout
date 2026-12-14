import sand3d as s3d
import math

PLATE_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
CENTRAL_RECESS_RADIUS = 15.0
CENTRAL_RECESS_DEPTH = 3.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 5.0
SLOT_CENTER_RADIUS = 30.0
OUTER_CHAMFER = 1.5
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_RADIUS = 30.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 2.0
RIB_LENGTH = 30.0
RIB_OFFSET = 10.0
NOTCH_W = 12.0
NOTCH_H = 4.0

plate = s3d.cylinder("BasePlate", PLATE_DIAMETER, PLATE_THICKNESS)
notch = s3d.extrude("NotchCutter", s3d.poly([(-NOTCH_W/2+OUTER_CHAMFER,-NOTCH_H/2),(NOTCH_W/2-OUTER_CHAMFER,-NOTCH_H/2),(NOTCH_W/2,-NOTCH_H/2+OUTER_CHAMFER),(NOTCH_W/2,NOTCH_H/2-OUTER_CHAMFER),(NOTCH_W/2-OUTER_CHAMFER,NOTCH_H/2),(-NOTCH_W/2+OUTER_CHAMFER,NOTCH_H/2),(-NOTCH_W/2,NOTCH_H/2-OUTER_CHAMFER),(-NOTCH_W/2,-NOTCH_H/2+OUTER_CHAMFER)]), PLATE_THICKNESS + RIB_HEIGHT + 2)
s3d.at(notch, z=-1)
s3d.cut(plate, notch)
s3d.pocket(plate, s3d.circle(CENTRAL_RECESS_RADIUS), depth=CENTRAL_RECESS_DEPTH, on=plate.face("top"))
diagonal = SLOT_CENTER_RADIUS / math.sqrt(2)
slot_tool = s3d.box("SlotCutter", SLOT_LENGTH, SLOT_WIDTH, PLATE_THICKNESS + RIB_HEIGHT + 2)
slots = s3d.at(slot_tool, on=[s3d.Frame((SLOT_CENTER_RADIUS,0,-1)), s3d.Frame((diagonal,diagonal,-1)), s3d.Frame((0,SLOT_CENTER_RADIUS,-1)), s3d.Frame((-diagonal,diagonal,-1)), s3d.Frame((-SLOT_CENTER_RADIUS,0,-1)), s3d.Frame((-diagonal,-diagonal,-1)), s3d.Frame((0,-SLOT_CENTER_RADIUS,-1)), s3d.Frame((diagonal,-diagonal,-1))])
s3d.cut(plate, slots)
rib_a = s3d.at(s3d.box("RibA", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), y=-RIB_OFFSET, z=PLATE_THICKNESS)
rib_b = s3d.at(s3d.box("RibB", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), y=-RIB_OFFSET, z=PLATE_THICKNESS)
s3d.join(plate, rib_a, rib_b)