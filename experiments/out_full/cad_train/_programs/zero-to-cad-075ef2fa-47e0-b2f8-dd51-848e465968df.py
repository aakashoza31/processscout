import sand3d as s3d

OUTER_DIAMETER = 18.0
THICKNESS = 1.0
BORE_DIAMETER = 8.0
SLOT_WIDTH = 2.0
SLOT_LENGTH = 5.0
EDGE_CHAMFER = 0.2

outer_radius = OUTER_DIAMETER / 2
slot_center_radius = outer_radius - SLOT_LENGTH / 2 - EDGE_CHAMFER
plate = s3d.cylinder("result", OUTER_DIAMETER, THICKNESS)
s3d.hole(plate, BORE_DIAMETER)
slot_profile = s3d.rect(SLOT_WIDTH, SLOT_LENGTH, chamfer=EDGE_CHAMFER)
slot_tool = s3d.extrude("slot cutter", slot_profile, THICKNESS * 3)
slot_tool = s3d.at(slot_tool, z=-THICKNESS)
slot_frames = [s3d.Frame((slot_center_radius, 0, 0)), s3d.Frame((0, slot_center_radius, 0)), s3d.Frame((-slot_center_radius, 0, 0)), s3d.Frame((0, -slot_center_radius, 0))]
s3d.cut(plate, s3d.at(slot_tool, on=slot_frames))