import sand3d as s3d
PLATE_LENGTH = 100
SECTION_WIDTH = 40
SECTION_HEIGHT = 20
HOLE_SPACING = 20
HOLE_DIAMETER = 4.5
CLEARANCE_HOLE_DIAMETER = HOLE_DIAMETER + 0.2
SLOT_WIDTH = 6
SLOT_LENGTH = PLATE_LENGTH * 0.8
RIB_WIDTH = 10
RIB_HEIGHT = 8
RIB_THICKNESS = 4
RIB_OFFSET_X = PLATE_LENGTH * 0.2
TOP_FACE_HOLE_X = PLATE_LENGTH * 0.4
CHAMFER_SIZE = 0.8
plate = s3d.at(s3d.box("Plate", PLATE_LENGTH, SECTION_WIDTH, SECTION_HEIGHT), z=RIB_THICKNESS)
rib = s3d.at(s3d.box("Underside rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), x=RIB_OFFSET_X - PLATE_LENGTH / 2)
s3d.join(plate, rib)
hole_points = [(-10, -30, 14), (-10, -10, 14), (-10, 10, 14), (-10, 30, 14), (-10, -20, 14), (-10, 0, 14), (-10, 20, 14)]
s3d.hole(plate, CLEARANCE_HOLE_DIAMETER, on=hole_points)
slot_cutter = s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), SECTION_HEIGHT + RIB_THICKNESS + 2 * CHAMFER_SIZE, both=True)
s3d.cut(plate, s3d.at(slot_cutter, z=12))
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")