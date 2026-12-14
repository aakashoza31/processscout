import sand3d as s3d

COLLAR_OUTER_DIA = 60.0
SHAFT_DIA = 30.0
COLLAR_LENGTH = 50.0
FLANGE_THICKNESS = 8.0
FLANGE_DIA = 45.0
SET_SCREW_DIA = 4.0
SET_SCREW_HEAD_DIA = 8.0
SET_SCREW_HEAD_DEPTH = 3.0
SET_SCREW_HEIGHT = 35.0
GROOVE_DEPTH = 2.0
GROOVE_WIDTH = 5.0
GROOVE_HEIGHT = 25.0
CHAMFER_SIZE = 1.0

collar = s3d.revolve("collar", [(15, 0), (15, 42), (22.5, 42), (22.5, 50), (30, 50), (30, 0)])
groove = s3d.cylinder("lubrication groove", 56, GROOVE_WIDTH)
groove = s3d.at(groove, z=GROOVE_HEIGHT)
collar = s3d.cut(collar, groove)
s3d.chamfer(collar, CHAMFER_SIZE, angle=20)