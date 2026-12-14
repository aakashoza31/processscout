import sand3d as s3d

FLANGE_LENGTH = 80.0
HEIGHT = 50.0
WEB_THICKNESS = 6.0
SHEET_THICKNESS = 4.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 12.0
RIB_OFFSET = 10.0
CHAMFER = 1.0

profile = s3d.extrude("z_profile", s3d.poly([(0, 0), (FLANGE_LENGTH, 0), (FLANGE_LENGTH - WEB_THICKNESS, HEIGHT), (WEB_THICKNESS, HEIGHT)]), SHEET_THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, SHEET_THICKNESS), x=WEB_THICKNESS / 2, y=HEIGHT / 2 + RIB_OFFSET)
s3d.join(profile, rib)
s3d.chamfer(profile, CHAMFER, edges="all")