import sand3d as s3d

HEX_DIA = 70
BASE_THICKNESS = 10
CHAMFER_DIST = 1
BOSS_DIA = 22
BOSS_DEPTH = 4
HOLE_DIA = 12
HOLE_RADIUS_DIST = 25
TAB_WIDTH = 20
TAB_DEPTH = 8
TAB_THICKNESS = 4
RIB_WIDTH = 30
RIB_HEIGHT = 5
RIB_THICKNESS = 2

base = s3d.extrude("Base", s3d.polygon(6, HEX_DIA), BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, edges="side")
s3d.hole(base, BOSS_DIA, depth=BOSS_DEPTH, on=base.face("top"))
s3d.hole(base, HOLE_DIA, on=s3d.ring(3, HOLE_RADIUS_DIST))
notch = s3d.box("TabCutter", TAB_THICKNESS, TAB_WIDTH, TAB_DEPTH)
notch = s3d.at(notch, x=24.244, y=14, z=1, rz=30)
s3d.cut(base, notch)
rib = s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS)
rib = s3d.at(rib, z=BASE_THICKNESS)
s3d.join(base, rib)