import sand3d as s3d
import math
PLATE_LENGTH = 80.0
PLATE_WIDTH = 30.0
PLATE_THICKNESS = 4.0
HEX_FLAT_TO_FLAT = 12.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 20.0
EDGE_CLEARANCE = 2.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.8
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 30.0
MOUNT_HOLE_OFFSET = 10.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 2.0
RIB_LENGTH = 20.0
HEX_POLYGON_DIAMETER = HEX_FLAT_TO_FLAT / math.cos(math.radians(30))
SLOT_CENTER_Y = PLATE_WIDTH / 2 - SLOT_WIDTH / 2 - EDGE_CLEARANCE
RIB_X = PLATE_LENGTH / 2 - RIB_LENGTH / 2 - EDGE_CLEARANCE
plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS)
hex_tool = s3d.at(s3d.extrude("hex_tool", s3d.polygon(6, HEX_POLYGON_DIAMETER), PLATE_THICKNESS), rz=30)
s3d.cut(plate, hex_tool)
slots = s3d.at(s3d.extrude("slot_tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS), on=s3d.grid(2, 2, PLATE_LENGTH / 2, 2 * SLOT_CENTER_Y))
s3d.cut(plate, slots)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING, 2 * MOUNT_HOLE_OFFSET))
rib = s3d.extrude("rib", s3d.rect(RIB_LENGTH, RIB_WIDTH), RIB_HEIGHT)
s3d.chamfer(rib, CHAMFER_DISTANCE, edges="top")
ribs = s3d.at(rib, on=[s3d.Frame((-RIB_X, 0, PLATE_THICKNESS)), s3d.Frame((RIB_X, 0, PLATE_THICKNESS))])
s3d.join(plate, ribs)