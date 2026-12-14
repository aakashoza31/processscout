import sand3d as s3d

FLANGE_DIAMETER = 80
FLANGE_THICKNESS = 10
CUTOUT_WIDTH = 30
CUTOUT_HEIGHT = 50
CUTOUT_FILLET = 2
HOLE_DIAMETER = 4.5
HOLE_SPACING = 40
RIB_THICKNESS = 2
RIB_WIDTH = 10
RIB_LENGTH = FLANGE_DIAMETER - 20
BOSS_DIAMETER = 20
BOSS_HEIGHT = 6
EDGE_CHAMFER = 1

flange = s3d.cylinder("flange", FLANGE_DIAMETER, FLANGE_THICKNESS)
cutout_y = -(FLANGE_DIAMETER / 2 - CUTOUT_HEIGHT / 2)
cutout = s3d.extrude("cutout", s3d.rect(CUTOUT_WIDTH, CUTOUT_HEIGHT, r=CUTOUT_FILLET), FLANGE_THICKNESS + 2)
cutout = s3d.at(cutout, y=cutout_y, z=-1)
s3d.cut(flange, cutout)
s3d.hole(flange, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING))
rib = s3d.box("rib", RIB_LENGTH, RIB_WIDTH, RIB_THICKNESS)
rib = s3d.at(rib, z=-RIB_THICKNESS)
s3d.join(flange, rib)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
boss = s3d.chamfer(boss, EDGE_CHAMFER, edges="bottom")
boss = s3d.at(boss, z=-(RIB_THICKNESS + BOSS_HEIGHT))
s3d.join(flange, boss)