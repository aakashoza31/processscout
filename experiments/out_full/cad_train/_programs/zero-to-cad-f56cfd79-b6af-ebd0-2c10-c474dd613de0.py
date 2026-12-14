import sand3d as s3d
import math
OUTER_DIA = 80.0
INNER_DIA = 30.0
WIDTH = 20.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 5.0
SIDE_POCKET_WIDTH = 12.0
SIDE_POCKET_DEPTH = 10.0
SIDE_POCKET_HEIGHT = 6.0
CHAMFER_DIST = 2.0
body = s3d.cylinder("Body", OUTER_DIA, WIDTH)
s3d.hole(body, INNER_DIA)
groove = s3d.cylinder("Groove cutter", OUTER_DIA - 2.0 * GROOVE_DEPTH, GROOVE_WIDTH)
groove = s3d.at(groove, z=(WIDTH - GROOVE_WIDTH) / 2.0)
s3d.cut(body, groove)
pocket = s3d.box("Side pocket cutter", SIDE_POCKET_DEPTH, SIDE_POCKET_WIDTH, SIDE_POCKET_HEIGHT)
pocket = s3d.at(pocket, x=OUTER_DIA / 2.0 - SIDE_POCKET_DEPTH / 2.0, z=-SIDE_POCKET_HEIGHT / 2.0)
s3d.cut(body, pocket)
s3d.chamfer(body, CHAMFER_DIST, angle=45)