import sand3d as s3d

BASE_WIDTH = 80.0
BASE_LENGTH = 50.0
TOP_WIDTH = 60.0
TOP_LENGTH = 30.0
HEIGHT = 70.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 12.0
RIB_SPACING_X = 30.0
RIB_SPACING_Y = 20.0
RIB_ROWS = 2
RIB_COLS = 3
BOLT_DIAMETER = 5.0
COUNTERBORE_DIA = 9.0
COUNTERBORE_DEPTH = 3.0
HOLE_MARGIN = 5.0
CHAMFER_SIZE = 1.0

body = s3d.loft("Bracket", s3d.at(s3d.rect(BASE_WIDTH, BASE_LENGTH), z=RIB_HEIGHT), s3d.at(s3d.rect(TOP_WIDTH, TOP_LENGTH), z=HEIGHT + RIB_HEIGHT))
s3d.chamfer(body, CHAMFER_SIZE, angle=45)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT + CHAMFER_SIZE / 100), z=0)
rib_frames = [s3d.Frame((x, y, 0)) for x, y in [(-25, -15), (-25, 5), (5, -15), (5, 5), (35, -15), (35, 5)]]
s3d.join(body, s3d.at(ribs, on=rib_frames))
half_tw = TOP_WIDTH / 2 - HOLE_MARGIN
half_tl = TOP_LENGTH / 2 - HOLE_MARGIN
hole_frames = [s3d.Frame((x, y, HEIGHT + RIB_HEIGHT)) for x, y in [(half_tw, half_tl), (-half_tw, half_tl), (half_tw, -half_tl), (-half_tw, -half_tl)]]
s3d.hole(body, BOLT_DIAMETER, on=hole_frames, cbore=(COUNTERBORE_DIA, COUNTERBORE_DEPTH))