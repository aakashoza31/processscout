import sand3d as s3d
OUTER_DIA = 80.0
INNER_DIA = 60.0
THICKNESS = 12.0
GROOVE_WIDTH = 3.0
GROOVE_DEPTH = 2.0
CHAMFER_SIZE = 1.0
NOTCH_WIDTH = 6.0
NOTCH_HEIGHT = 4.0
NOTCH_DEPTH = 2.0
RELIEF_HOLE_DIA = 4.0
RELIEF_HOLE_OFFSET = 4.0

collar = s3d.tube("collar", OUTER_DIA, INNER_DIA, THICKNESS)
s3d.cut(collar, s3d.at(s3d.cylinder("groove tool", INNER_DIA + 2 * GROOVE_WIDTH, GROOVE_DEPTH), z=THICKNESS / 2 - GROOVE_DEPTH / 2))
s3d.cut(collar, s3d.at(s3d.box("notch tool", NOTCH_DEPTH, NOTCH_WIDTH, NOTCH_HEIGHT), x=OUTER_DIA / 2 - NOTCH_DEPTH / 2, z=-NOTCH_HEIGHT / 2))
s3d.chamfer(collar, CHAMFER_SIZE, edges="top")