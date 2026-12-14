import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 40.0
RIB_THICKNESS = 5.0
FILLET_RADIUS = 3.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 70.0
SLOT_DEPTH_FACTOR = 0.6
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 15.0
EDGE_CHAMFER = 1.5

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
slot_depth = PLATE_THICKNESS * SLOT_DEPTH_FACTOR
slot = s3d.extrude("slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), slot_depth + PLATE_THICKNESS)
slot = s3d.at(slot, z=PLATE_THICKNESS-slot_depth/2, rz=45)
slots = s3d.at(s3d.copy(slot), on=[s3d.Frame((0, PLATE_WIDTH/4, 0)), s3d.Frame((0, -PLATE_WIDTH/4, 0))])
s3d.cut(plate, slots)
s3d.delete(slot)
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT, r=FILLET_RADIUS), RIB_THICKNESS, taper=math.degrees(math.atan(EDGE_CHAMFER/RIB_THICKNESS)))
rib = s3d.at(rib, z=PLATE_THICKNESS)
s3d.join(plate, rib)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH-2*HOLE_OFFSET, PLATE_WIDTH-2*HOLE_OFFSET))