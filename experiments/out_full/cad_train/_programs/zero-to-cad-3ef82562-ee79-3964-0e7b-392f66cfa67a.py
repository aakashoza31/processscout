import sand3d as s3d
PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 10.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 2.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 5.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 6.0
HOLE_SPACING_Y = 20.0
COLUMN_SPACING_X = 30.0
EDGE_MARGIN = 10.0
CHAMFER_DISTANCE = 1.0

inner_length = PLATE_LENGTH - 2 * GROOVE_WIDTH
inner_width = PLATE_WIDTH - 2 * GROOVE_WIDTH
plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="bottom")
# The annular pocket is the area inside the plate outline and outside its inner rectangle.
groove_tool = s3d.extrude("Groove tool", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), GROOVE_DEPTH)
groove_inner = s3d.extrude("Groove inner", s3d.rect(inner_length, inner_width), GROOVE_DEPTH + 2.0)
groove_tool = s3d.cut(groove_tool, s3d.at(groove_inner, z=-1.0))
groove_tool = s3d.at(groove_tool, z=PLATE_THICKNESS - GROOVE_DEPTH)
plate = s3d.cut(plate, groove_tool)
rib = s3d.at(s3d.box("Central rib", RIB_WIDTH, PLATE_WIDTH, RIB_HEIGHT), z=PLATE_THICKNESS)
plate = s3d.join(plate, rib)