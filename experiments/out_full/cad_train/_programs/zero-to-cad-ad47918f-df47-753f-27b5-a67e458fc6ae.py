import sand3d as s3d

PANEL_WIDTH = 100.0
PANEL_HEIGHT = 70.0
PANEL_THICKNESS = 4.0
CORNER_RADIUS = 5.0
NOTCH_WIDTH = 30.0
NOTCH_DEPTH = 8.0
HOLE_DIAMETER = 4.2
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
NUM_HOLES_ROW = 4
NUM_HOLES_COL = 2
RIB_WIDTH = 6.0
RIB_HEIGHT = 12.0
RIB_SPACING = 20.0
CHAMFER_LEN = 1.0

panel = s3d.extrude("Panel", s3d.poly([(-PANEL_WIDTH / 2, -PANEL_HEIGHT / 2), (PANEL_WIDTH / 2, -PANEL_HEIGHT / 2), (PANEL_WIDTH / 2, PANEL_HEIGHT / 2), (NOTCH_WIDTH / 2, PANEL_HEIGHT / 2), (NOTCH_WIDTH / 2, PANEL_HEIGHT / 2 + NOTCH_DEPTH), (-NOTCH_WIDTH / 2, PANEL_HEIGHT / 2 + NOTCH_DEPTH), (-NOTCH_WIDTH / 2, PANEL_HEIGHT / 2), (-PANEL_WIDTH / 2, PANEL_HEIGHT / 2)]), PANEL_THICKNESS)
hole_frames = [s3d.Frame((x, y, 0)) for x in (-35.0, -15.0, 15.0, 35.0) for y in (-22.5, -7.5, 7.5, 22.5)]
s3d.hole(panel, HOLE_DIAMETER, on=hole_frames)
s3d.chamfer(panel, CHAMFER_LEN, edges="top")
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, PANEL_THICKNESS / 2), on=[s3d.Frame((x, y, 0)) for x in (-35.0, -15.0, 5.0, 25.0) for y in (-25.0, -5.0, 15.0)])
s3d.join(panel, ribs)
s3d.transform(panel, z=2.0)