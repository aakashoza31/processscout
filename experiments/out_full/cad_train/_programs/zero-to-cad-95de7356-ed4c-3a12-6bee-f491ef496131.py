import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 12.0
POCKET_LENGTH = 50.0
POCKET_WIDTH = 30.0
POCKET_WALL_THICKNESS = 2.0
POCKET_BOTTOM_THICKNESS = 2.0
SLOT_LENGTH = 60.0
SLOT_WIDTH = 8.0
CORNER_HOLE_OFFSET = 10.0
COUNTERBORE_RADIUS = 2.5
COUNTERBORE_OUTER = 5.0
COUNTERBORE_DEPTH = 3.0
FILLET_RADIUS = 3.0
CHAMFER_SIZE = 0.5
RIB_HEIGHT = 4.0
RIB_THICKNESS = 6.0
RIB_OFFSET_Z = -6.0

plate = s3d.extrude("base", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS)
pocket = s3d.at(s3d.box("pocket cutter", POCKET_LENGTH, POCKET_WIDTH, PLATE_THICKNESS), z=POCKET_BOTTOM_THICKNESS)
plate = s3d.cut(plate, pocket)

slot_center_offset = PLATE_WIDTH / 2 - SLOT_WIDTH / 2 - CORNER_HOLE_OFFSET
slot_tool = s3d.box("slot cutter", SLOT_LENGTH, SLOT_WIDTH, PLATE_THICKNESS + 2 * POCKET_BOTTOM_THICKNESS)
slots = s3d.at(slot_tool, y=slot_center_offset, z=PLATE_THICKNESS / 2)
other_slot = s3d.at(s3d.copy(slot_tool), y=-slot_center_offset, z=PLATE_THICKNESS / 2)
plate = s3d.cut(plate, slots, other_slot)

hole_x = (PLATE_LENGTH - 2 * CORNER_HOLE_OFFSET) / 2
hole_y = (PLATE_WIDTH - 2 * CORNER_HOLE_OFFSET) / 2
plate = s3d.hole(plate, 2 * COUNTERBORE_RADIUS, on=s3d.grid(2, 2, 2 * hole_x, 2 * hole_y), cbore=(2 * COUNTERBORE_OUTER, COUNTERBORE_DEPTH))

rib_depth = PLATE_THICKNESS / 2
rib = s3d.at(s3d.box("underside rib", RIB_THICKNESS, RIB_HEIGHT, rib_depth), z=RIB_OFFSET_Z + PLATE_THICKNESS / 2)
plate = s3d.join(plate, rib)
plate = s3d.chamfer(plate, CHAMFER_SIZE, angle=45)
