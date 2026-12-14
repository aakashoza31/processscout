import sand3d as s3d

CAP_DIAMETER = 80.0
CAP_THICKNESS = 15.0
GROOVE_DEPTH = 4.0
GROOVE_WIDTH = 12.0
GROOVE_FILLET = 1.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 30.0
EDGE_CHAMFER = 0.8
BOSS_HEIGHT = 6.0
BOSS_DIAMETER = 30.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 4.0
RIB_SPACING = 20.0

cap = s3d.revolve("Cap", [(0, 0), (CAP_DIAMETER / 2 - EDGE_CHAMFER, 0), (CAP_DIAMETER / 2, EDGE_CHAMFER), (CAP_DIAMETER / 2, CAP_THICKNESS), (0, CAP_THICKNESS)])
cap = s3d.at(cap, z=BOSS_HEIGHT)
groove = s3d.extrude("Groove", s3d.rect(GROOVE_WIDTH, CAP_DIAMETER - 20, r=GROOVE_FILLET), GROOVE_DEPTH)
groove = s3d.at(groove, z=BOSS_HEIGHT + CAP_THICKNESS - GROOVE_DEPTH)
s3d.cut(cap, groove)

boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(cap, boss)
s3d.hole(cap, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING), depth=CAP_THICKNESS + BOSS_HEIGHT + 2)
s3d.hole(cap, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING, on=cap.face("bottom")), csk=(HOLE_DIAMETER * 1.5, 45))

rib_tool = s3d.box("Rib pocket tool", RIB_THICKNESS + 1, RIB_THICKNESS, RIB_HEIGHT)
rib_tool = s3d.at(rib_tool, x=CAP_DIAMETER / 2 - RIB_THICKNESS / 2, z=BOSS_HEIGHT + CAP_THICKNESS / 2)
s3d.cut(cap, s3d.at(rib_tool, on=s3d.grid(1, 2, 0, RIB_SPACING)))