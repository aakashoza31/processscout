import sand3d as s3d

PLATE_DIAMETER = 80.0
PLATE_THICKNESS = 8.0
CENTRAL_HOLE_DIAMETER = 12.0
HEX_SLOT_DIAMETER = 10.0
HEX_SLOT_COUNT = 12
SLOT_MARGIN = 2.0
CHAMFER_SIZE = 1.0
RIB_WIDTH = 30.0
RIB_LENGTH = 10.0
RIB_HEIGHT = 4.0

slot_radius = PLATE_DIAMETER / 2 - HEX_SLOT_DIAMETER / 2 - SLOT_MARGIN
plate = s3d.cylinder("BasePlate", PLATE_DIAMETER, PLATE_THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
hex_tool = s3d.extrude("HexSlot", s3d.polygon(6, HEX_SLOT_DIAMETER), PLATE_THICKNESS + RIB_HEIGHT, both=True)
hex_tools = s3d.at(hex_tool, on=s3d.ring(HEX_SLOT_COUNT, slot_radius))
s3d.cut(plate, hex_tools)
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_LENGTH, chamfer=CHAMFER_SIZE), RIB_HEIGHT)
rib = s3d.at(rib, z=PLATE_THICKNESS)
s3d.join(plate, rib)