import sand3d as s3d

PLATE_DIAMETER = 80.0
PLATE_THICKNESS = 10.0
OUTER_CHAMFER = 2.0
SLOT_WIDTH = 20.0
SLOT_LENGTH = 40.0
HOLE_HEX_SIDE = 3.0
HOLE_RING_RADIUS = 25.0
HOLE_COUNT = 12

plate_radius = PLATE_DIAMETER / 2
chamfer_start_z = PLATE_THICKNESS - OUTER_CHAMFER
top_radius = plate_radius - OUTER_CHAMFER
profile = s3d.poly([(0, 0), (plate_radius, 0), (plate_radius, chamfer_start_z), (top_radius, PLATE_THICKNESS), (0, PLATE_THICKNESS)])
plate = s3d.revolve("Plate", profile)
slot_tool = s3d.at(s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), PLATE_THICKNESS * 1.2), z=-PLATE_THICKNESS * 0.1)
s3d.cut(plate, slot_tool)
hex_profile = s3d.polygon(6, HOLE_HEX_SIDE)
hex_tool = s3d.at(s3d.extrude("Hex cutter", hex_profile, PLATE_THICKNESS * 1.2), z=-PLATE_THICKNESS * 0.1)
s3d.cut(plate, s3d.at(hex_tool, on=s3d.ring(HOLE_COUNT, HOLE_RING_RADIUS)))