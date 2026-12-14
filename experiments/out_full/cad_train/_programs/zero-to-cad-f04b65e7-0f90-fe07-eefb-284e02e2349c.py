import sand3d as s3d

FRAME_LENGTH = 80.0
FRAME_WIDTH = 50.0
FRAME_THICKNESS = 5.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
CORNER_RADIUS = 4.0
HOLE_DIAMETER = 3.5
HOLE_SPACING_X = 15.0
HOLE_SPACING_Y = 12.0
TOP_ROW_HOLES = 4
BOTTOM_ROW_HOLES = 3
CHAMFER_DISTANCE = 0.5
POCKET_MARGIN = 10.0

pocket_length = FRAME_LENGTH - 2 * POCKET_MARGIN
pocket_width = FRAME_WIDTH - 2 * POCKET_MARGIN
inner_length = FRAME_LENGTH - 2 * RIB_WIDTH
inner_width = FRAME_WIDTH - 2 * RIB_WIDTH

plate = s3d.extrude("Plate", s3d.rect(FRAME_LENGTH, FRAME_WIDTH, r=CORNER_RADIUS), FRAME_THICKNESS)
pocket = s3d.box("Pocket cutter", pocket_length, pocket_width, FRAME_THICKNESS + 0.1)
s3d.cut(plate, s3d.at(pocket, z=-0.05))
rib = s3d.extrude("Inner rib", s3d.rect(inner_length, inner_width, r=CORNER_RADIUS), RIB_HEIGHT)
s3d.join(plate, rib)
top_holes = s3d.grid(TOP_ROW_HOLES, 1, HOLE_SPACING_X).move(y=HOLE_SPACING_Y / 2)
bottom_holes = s3d.grid(BOTTOM_ROW_HOLES, 1, HOLE_SPACING_X).move(y=-HOLE_SPACING_Y / 2)
s3d.hole(plate, HOLE_DIAMETER, on=top_holes)
s3d.hole(plate, HOLE_DIAMETER, on=bottom_holes)