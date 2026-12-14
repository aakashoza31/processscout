import sand3d as s3d

LENGTH = 80.0
WEB_H = 30.0
WEB_T = 5.0
FLANGE_W = 30.0
FLANGE_T = 5.0
CHAMFER = 1.0
HOLE_D = 6.0
HOLE_SPACING = 25.0
RIB_H = 8.0
RIB_T = 3.0
RIB_DEPTH = 5.0
SLOT_W = 4.0
SLOT_L = 20.0

profile = s3d.poly([(-FLANGE_W / 2, -WEB_H / 2 - FLANGE_T), (FLANGE_W / 2, -WEB_H / 2 - FLANGE_T), (FLANGE_W / 2, -WEB_H / 2), (WEB_T / 2, -WEB_H / 2), (WEB_T / 2, WEB_H / 2), (FLANGE_W / 2, WEB_H / 2), (FLANGE_W / 2, WEB_H / 2 + FLANGE_T), (-FLANGE_W / 2, WEB_H / 2 + FLANGE_T), (-WEB_T / 2, WEB_H / 2), (-WEB_T / 2, -WEB_H / 2), (-FLANGE_W / 2, -WEB_H / 2)])
part = s3d.extrude("Part", profile, LENGTH)
s3d.chamfer(part, CHAMFER, edges="side")
s3d.hole(part, HOLE_D, on=s3d.grid(2, 1, HOLE_SPACING, 0).move(y=WEB_H / 2 + FLANGE_T / 2))
s3d.hole(part, HOLE_D, on=s3d.grid(2, 1, HOLE_SPACING, 0).move(y=-(WEB_H / 2 + FLANGE_T / 2)))
s3d.pocket(part, s3d.slot(SLOT_L, SLOT_W), depth=LENGTH, on=part.face("top"))
rib = s3d.box("Rib", RIB_H, RIB_T, RIB_DEPTH)
rib = s3d.at(rib, x=0, y=0, z=LENGTH)
s3d.join(part, rib)