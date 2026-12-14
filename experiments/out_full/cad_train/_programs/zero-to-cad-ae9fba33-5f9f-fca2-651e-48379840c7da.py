import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
PROTRUSION_DIAMETER = 30.0
PROTRUSION_HEIGHT = 12.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 6.0
SLOT_ANGLE = 45.0
CORNER_HOLE_DIAMETER = 8.0
CORNER_HOLE_OFFSET = 15.0
COUNTERBORE_DIAMETER = 12.0
COUNTERBORE_DEPTH = 3.0
EDGE_CHAMFER = 1.0

slot_offset = PLATE_LENGTH / 2 - CORNER_HOLE_OFFSET - SLOT_LENGTH / 2
hole_x = PLATE_LENGTH / 2 - CORNER_HOLE_OFFSET
hole_y = PLATE_WIDTH / 2 - CORNER_HOLE_OFFSET
plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=EDGE_CHAMFER), PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("protrusion", PROTRUSION_DIAMETER, PROTRUSION_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
slot_tool = s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + PROTRUSION_HEIGHT)
s3d.cut(plate,
    s3d.at(s3d.copy(slot_tool), x=0, y=slot_offset * 2 ** 0.5, z=0, rz=SLOT_ANGLE),
    s3d.at(s3d.copy(slot_tool), x=-slot_offset * 2 ** 0.5, y=0, z=0, rz=SLOT_ANGLE),
    s3d.at(s3d.copy(slot_tool), x=0, y=-slot_offset * 2 ** 0.5, z=0, rz=SLOT_ANGLE),
    s3d.at(slot_tool, x=slot_offset * 2 ** 0.5, y=0, z=0, rz=SLOT_ANGLE))
s3d.hole(plate, CORNER_HOLE_DIAMETER / 2, on=s3d.grid(2, 2, 2 * hole_x, 2 * hole_y), cbore=(COUNTERBORE_DIAMETER / 2, COUNTERBORE_DEPTH))