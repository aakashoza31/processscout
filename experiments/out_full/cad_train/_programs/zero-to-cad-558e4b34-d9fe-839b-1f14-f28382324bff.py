import sand3d as s3d

TOTAL_LEG_LENGTH_LONG = 80.0
LEG_WIDTH_VERTICAL = 20.0
LEG_WIDTH_HORIZONTAL = 15.0
LEG_LENGTH_HORIZONTAL = 60.0
MATERIAL_THICKNESS = 8.0
CHAMFER_SIZE = 1.0

bracket = s3d.extrude("LBracket", s3d.poly([(-17.5, -40.0), (-17.5, 40.0), (2.5, 40.0), (2.5, 20.0), (17.5, 20.0), (17.5, -40.0), (2.5, -40.0)]), MATERIAL_THICKNESS)
s3d.chamfer(bracket, CHAMFER_SIZE, edges="all")