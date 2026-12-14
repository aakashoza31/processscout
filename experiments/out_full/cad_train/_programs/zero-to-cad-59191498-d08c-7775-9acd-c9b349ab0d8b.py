import sand3d as s3d
import math

THICKNESS = 5.0
CENTER_WIDTH = 40.0
CENTER_HEIGHT = 30.0
APERTURE_WIDTH = 20.0
APERTURE_HEIGHT = 12.0
TAB_WIDTH = 12.0
TAB_LENGTH = 30.0
TAB_ANGLE = 30.0
CSK_HOLE_DIAMETER = 4.0
CSK_DIAMETER = 8.0
CSK_ANGLE = 90.0
CHAMFER_DIST = 0.5

offset = TAB_LENGTH * math.tan(math.radians(TAB_ANGLE))
csk_depth = (CSK_DIAMETER - CSK_HOLE_DIAMETER) / 2 / math.tan(math.radians(CSK_ANGLE / 2))
plate = s3d.extrude("Plate", s3d.poly([
    (-CENTER_WIDTH / 2 - TAB_LENGTH, -TAB_WIDTH / 2 - offset),
    (-CENTER_WIDTH / 2 - TAB_LENGTH, TAB_WIDTH / 2 + offset),
    (-TAB_WIDTH / 2 - offset, CENTER_HEIGHT / 2 + TAB_LENGTH),
    (TAB_WIDTH / 2 + offset, CENTER_HEIGHT / 2 + TAB_LENGTH),
    (CENTER_WIDTH / 2 + TAB_LENGTH, TAB_WIDTH / 2 + offset),
    (CENTER_WIDTH / 2 + TAB_LENGTH, -TAB_WIDTH / 2 - offset),
    (TAB_WIDTH / 2 + offset, -CENTER_HEIGHT / 2 - TAB_LENGTH),
    (-TAB_WIDTH / 2 - offset, -CENTER_HEIGHT / 2 - TAB_LENGTH),
]), THICKNESS)
aperture = s3d.extrude("Aperture cutter", s3d.rect(APERTURE_WIDTH, APERTURE_HEIGHT), THICKNESS)
s3d.cut(plate, aperture)
s3d.hole(plate, CSK_HOLE_DIAMETER, csk=(CSK_DIAMETER, CSK_ANGLE), on=[(0, CENTER_HEIGHT / 2), (CENTER_WIDTH / 2, 0), (0, -CENTER_HEIGHT / 2), (-CENTER_WIDTH / 2, 0)])
s3d.chamfer(plate, CHAMFER_DIST, edges="side")