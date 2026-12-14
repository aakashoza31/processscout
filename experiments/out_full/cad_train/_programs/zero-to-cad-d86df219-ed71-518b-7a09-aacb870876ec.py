import sand3d as s3d

PLATE_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
HOLE_DIAMETER = 20.0
ANNULUS_OUTER_DIAMETER = 50.0
ANNULUS_HEIGHT = 3.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 12.0
SLOT_COUNT = 8
SLOT_OFFSET = 5.0
CHAMFER_DISTANCE = 0.8

plate = s3d.cylinder("plate", PLATE_DIAMETER, PLATE_THICKNESS)
annulus = s3d.at(s3d.tube("raised_annulus", ANNULUS_OUTER_DIAMETER, HOLE_DIAMETER, ANNULUS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, annulus)
s3d.hole(plate, HOLE_DIAMETER)
slot_radius = PLATE_DIAMETER / 2 - SLOT_OFFSET - SLOT_LENGTH / 2
slot_profile = s3d.rect(SLOT_WIDTH, SLOT_LENGTH, chamfer=CHAMFER_DISTANCE)
slot_tool = s3d.extrude("slot_cutter", slot_profile, PLATE_THICKNESS + ANNULUS_HEIGHT + 2 * (PLATE_THICKNESS + ANNULUS_HEIGHT))
slot_frames = s3d.ring(SLOT_COUNT, slot_radius)
slot_tools = s3d.at(slot_tool, on=slot_frames, z=-(PLATE_THICKNESS + ANNULUS_HEIGHT))
s3d.cut(plate, slot_tools)