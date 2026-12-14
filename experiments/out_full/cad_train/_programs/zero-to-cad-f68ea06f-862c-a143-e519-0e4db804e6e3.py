import sand3d as s3d

PLATE_LENGTH = 80
PLATE_WIDTH = 80
PLATE_THICKNESS = 5
RIB_THICKNESS = 2
RIB_WIDTH = 5
RIB_OVERLAP = 1.0
RIB_COUNT_PER_SIDE = 6
CENTRAL_HOLE_DIAMETER = 12
CORNER_HOLE_DIAMETER = 5
CORNER_HOLE_OFFSET = 10
CHAMFER_DISTANCE = 0.5

rib_spacing_x = (PLATE_WIDTH - 2 * CORNER_HOLE_OFFSET - RIB_WIDTH) / (RIB_COUNT_PER_SIDE - 1)
rib_spacing_y = (PLATE_LENGTH - 2 * CORNER_HOLE_OFFSET - RIB_WIDTH) / (RIB_COUNT_PER_SIDE - 1)
rib_length = RIB_THICKNESS + RIB_OVERLAP
plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
rib = s3d.extrude("Rib", s3d.rect(rib_length, RIB_WIDTH), PLATE_THICKNESS)
ribs_pos_x = s3d.at(s3d.copy(rib), on=s3d.grid(1, RIB_COUNT_PER_SIDE, 0, rib_spacing_x).move(x=PLATE_LENGTH / 2 + RIB_THICKNESS / 2), z=PLATE_THICKNESS)
ribs_neg_x = s3d.at(s3d.copy(rib), on=s3d.grid(1, RIB_COUNT_PER_SIDE, 0, rib_spacing_x).move(x=-PLATE_LENGTH / 2 - RIB_THICKNESS / 2), z=PLATE_THICKNESS)
ribs_pos_y = s3d.at(s3d.copy(rib), on=s3d.grid(RIB_COUNT_PER_SIDE, 1, rib_spacing_y).move(y=PLATE_WIDTH / 2 + RIB_THICKNESS / 2), z=PLATE_THICKNESS)
ribs_neg_y = s3d.at(s3d.copy(rib), on=s3d.grid(RIB_COUNT_PER_SIDE, 1, rib_spacing_y).move(y=-PLATE_WIDTH / 2 - RIB_THICKNESS / 2), z=PLATE_THICKNESS)
s3d.delete(rib)
s3d.join(plate, ribs_pos_x, ribs_neg_x, ribs_pos_y, ribs_neg_y)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
s3d.hole(plate, CORNER_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * CORNER_HOLE_OFFSET, PLATE_WIDTH - 2 * CORNER_HOLE_OFFSET))