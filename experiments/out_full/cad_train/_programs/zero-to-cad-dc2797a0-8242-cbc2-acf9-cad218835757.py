import sand3d as s3d

OUTER_DIAMETER = 80.0
CASE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
TAB_WIDTH = 30.0
TAB_THICKNESS = 5.0
TAB_HEIGHT = 10.0
FIN_COUNT = 4
FIN_THICKNESS = 1.0
FIN_HEIGHT = 4.0
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIA = 3.0

base = s3d.cylinder("LEDDriverCase", OUTER_DIAMETER, CASE_HEIGHT)
s3d.hole(base, MOUNT_HOLE_DIA, on=[(OUTER_DIAMETER / 2 - WALL_THICKNESS / 2, 0), (-(OUTER_DIAMETER / 2 - WALL_THICKNESS / 2), 0)])
fin_spacing = (TAB_WIDTH - FIN_COUNT * FIN_THICKNESS) / (FIN_COUNT + 1)
groove = s3d.extrude("FinCutter", s3d.rect(FIN_THICKNESS, FIN_HEIGHT), TAB_THICKNESS)
grooves = s3d.at(groove, on=[s3d.Frame((fin_spacing + FIN_THICKNESS / 2 + 1 * (FIN_THICKNESS + fin_spacing), CASE_HEIGHT + TAB_HEIGHT / 2, 0)), s3d.Frame((fin_spacing + FIN_THICKNESS / 2 + 2 * (FIN_THICKNESS + fin_spacing), CASE_HEIGHT + TAB_HEIGHT / 2, 0)), s3d.Frame((fin_spacing + FIN_THICKNESS / 2 + 3 * (FIN_THICKNESS + fin_spacing), CASE_HEIGHT + TAB_HEIGHT / 2, 0))])
s3d.cut(base, grooves)