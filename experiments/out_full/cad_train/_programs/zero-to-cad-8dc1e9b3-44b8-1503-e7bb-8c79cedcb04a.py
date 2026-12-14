import sand3d as s3d

BAR_LENGTH = 80.0
BAR_WIDTH = 30.0
BASE_HEIGHT = 8.0
WEB_WIDTH = 10.0
WEB_HEIGHT = 12.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 10.0
RIB_THICKNESS = 5.0
CHAMFER_DIST = 0.8
BOLT_DIA = 4.0
BOLT_HEAD_DIA = 7.0
BOLT_HEAD_DEPTH = 3.0

profile = s3d.poly([(-BAR_WIDTH / 2, 0), (-BAR_WIDTH / 2, BASE_HEIGHT), (-WEB_WIDTH / 2, BASE_HEIGHT), (-WEB_WIDTH / 2, BASE_HEIGHT + WEB_HEIGHT), (WEB_WIDTH / 2, BASE_HEIGHT + WEB_HEIGHT), (WEB_WIDTH / 2, BASE_HEIGHT), (BAR_WIDTH / 2, BASE_HEIGHT), (BAR_WIDTH / 2, 0)], chamfer=CHAMFER_DIST)
bar = s3d.extrude("ClampBar", profile, BAR_LENGTH)
rib = s3d.box("SideRib", RIB_THICKNESS + CHAMFER_DIST, RIB_WIDTH, RIB_HEIGHT)
rib = s3d.at(rib, x=BAR_WIDTH / 2 + RIB_THICKNESS / 2 - CHAMFER_DIST / 2)
ribs = [s3d.copy(rib), s3d.transform(s3d.copy(rib), mirror="x")]
bar = s3d.join(bar, ribs[0])
bar = s3d.join(bar, ribs[1])
bar = s3d.hole(bar, BOLT_DIA, on=s3d.Frame((0, 0, BAR_LENGTH)), cbore=(BOLT_HEAD_DIA, BOLT_HEAD_DEPTH))
bar = s3d.transform(bar, y=-8.5, z=5)
