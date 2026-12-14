import sand3d as s3d

FLANGE_SIZE = 80
THICKNESS = 10
CHAMFER_SIZE = 1
CENTRAL_HOLE_DIA = 20
SIDE_HOLE_DIA = 8
EDGE_MARGIN = 12
SIDE_HOLE_PATTERN_COUNT = 5
RIB_THICKNESS = 5
RIB_HEIGHT = 6

hole_frames_x = [s3d.Frame((0, -28, THICKNESS / 2), normal=(1, 0, 0)), s3d.Frame((0, -14, THICKNESS / 2), normal=(1, 0, 0)), s3d.Frame((0, 0, THICKNESS / 2), normal=(1, 0, 0)), s3d.Frame((0, 14, THICKNESS / 2), normal=(1, 0, 0)), s3d.Frame((0, 28, THICKNESS / 2), normal=(1, 0, 0))]
hole_frames_y = [s3d.Frame((-28, 0, THICKNESS / 2), normal=(0, 1, 0)), s3d.Frame((-14, 0, THICKNESS / 2), normal=(0, 1, 0)), s3d.Frame((0, 0, THICKNESS / 2), normal=(0, 1, 0)), s3d.Frame((14, 0, THICKNESS / 2), normal=(0, 1, 0)), s3d.Frame((28, 0, THICKNESS / 2), normal=(0, 1, 0))]
rib_span = FLANGE_SIZE - 2 * EDGE_MARGIN
base = s3d.extrude("Flange", s3d.rect(FLANGE_SIZE, FLANGE_SIZE, chamfer=CHAMFER_SIZE), THICKNESS)
s3d.hole(base, CENTRAL_HOLE_DIA)
s3d.hole(base, SIDE_HOLE_DIA, on=hole_frames_x)
s3d.hole(base, SIDE_HOLE_DIA, on=hole_frames_y)
rib_x = s3d.at(s3d.box("RibX", rib_span, RIB_THICKNESS, RIB_HEIGHT), z=THICKNESS)
rib_y = s3d.at(s3d.box("RibY", RIB_THICKNESS, rib_span, RIB_HEIGHT), z=THICKNESS)
s3d.join(base, rib_x, rib_y)