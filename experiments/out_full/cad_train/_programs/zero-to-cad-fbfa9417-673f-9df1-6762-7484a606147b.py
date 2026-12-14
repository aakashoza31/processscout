import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
EDGE_CHAMFER = 1.0
OCTAGON_RADIUS = 3.0
ROW_SPACING = 12.0
COL_SPACING = 20.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.chamfer(plate, EDGE_CHAMFER, edges="top")
hole_tool = s3d.extrude("Octagonal hole tool", s3d.polygon(8, OCTAGON_RADIUS), PLATE_THICKNESS)
hole_tools = s3d.at(hole_tool, on=[s3d.Frame((-COL_SPACING, ROW_SPACING / 2, 0)), s3d.Frame((0, ROW_SPACING / 2, 0)), s3d.Frame((COL_SPACING, ROW_SPACING / 2, 0)), s3d.Frame((-COL_SPACING / 2, -ROW_SPACING / 2, 0)), s3d.Frame((COL_SPACING / 2, -ROW_SPACING / 2, 0))])
s3d.cut(plate, hole_tools)