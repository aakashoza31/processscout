import sand3d as s3d
OUTER_DIA = 80.0
INNER_DIA = 40.0
THICKNESS = 15.0
SPLIT_GAP = 2.0
SET_SCREW_DIA = 5.0
CHAMFER_DIST = 0.8
RIB_THICKNESS = 2.0
RIB_HEIGHT = 5.0
RIB_COUNT = 6
OUTER_CHAMFER = 0.5

collar = s3d.cylinder("parametric_split_ring", OUTER_DIA, THICKNESS)
s3d.hole(collar, INNER_DIA)
s3d.hole(collar, SET_SCREW_DIA, on=s3d.ring(4, (OUTER_DIA + INNER_DIA) / 4))
s3d.chamfer(collar, CHAMFER_DIST, angle=20)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, THICKNESS), on=s3d.ring(RIB_COUNT, OUTER_DIA / 2 - RIB_THICKNESS / 2))
s3d.join(collar, ribs)
s3d.chamfer(collar, OUTER_CHAMFER, angle=20)