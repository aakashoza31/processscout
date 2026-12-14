import sand3d as s3d

LEG_LENGTH = 60.0
LEG_WIDTH = 20.0
THICKNESS = 3.0
BEND_RADIUS = 2.0
TAB_LENGTH = 15.0
TAB_WIDTH = 10.0
HOLE_DIA = 5.0
HOLE_OFFSET = 5.0
CHAMFER_DIST = 0.5
RIB_WIDTH = 5.0
RIB_LENGTH = 30.0
POCKET_WIDTH = 8.0
POCKET_HEIGHT = 6.0

base = s3d.extrude("Result", s3d.poly([
    (-35.0,-30.0), (25.0,-30.0), (25.0,-25.0), (35.0,-25.0),
    (35.0,-15.0), (25.0,-15.0), (25.0,-10.0), (-15.0,-10.0),
    (-15.0,30.0), (-35.0,30.0)
], chamfer=CHAMFER_DIST), THICKNESS)
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT, chamfer=CHAMFER_DIST), depth=THICKNESS/2, on=base.face("top").move(x=-25.0,y=0.0))
s3d.hole(base, HOLE_DIA, on=[(-25.0,-25.0),(-25.0,25.0),(-30.0,-20.0),(20.0,-20.0)])