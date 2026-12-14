import sand3d as s3d

FLANGE_DIA = 80
FLANGE_THK = 8
BOSS_DIA = 30
BOSS_HT = 12
CLEARANCE_HOLE_DIA = 6
CLEARANCE_HOLE_RADIUS = 30
NUM_CLEARANCE_HOLES = 8
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_RADIUS = 35
CHAMFER_DIST = 1.5
RIB_WIDTH = 5
RIB_HEIGHT = 2
RIB_SPACING = 15

flange = s3d.at(s3d.cylinder("Flange", FLANGE_DIA, FLANGE_THK), z=RIB_HEIGHT)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIA, BOSS_HT), z=FLANGE_THK + RIB_HEIGHT)
s3d.join(flange, boss)
rib = s3d.at(s3d.extrude("Underside rib", s3d.rect(RIB_SPACING, RIB_WIDTH), RIB_HEIGHT), y=-RIB_SPACING / 2)
s3d.join(flange, rib, s3d.transform(s3d.copy(rib), mirror="y"))
s3d.hole(flange, CLEARANCE_HOLE_DIA, on=s3d.ring(NUM_CLEARANCE_HOLES, CLEARANCE_HOLE_RADIUS))
s3d.hole(flange, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_RADIUS))