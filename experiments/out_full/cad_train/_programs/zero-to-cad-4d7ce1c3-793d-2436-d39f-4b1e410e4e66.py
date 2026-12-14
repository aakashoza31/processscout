import sand3d as s3d

OVERALL_WIDTH = 80.0
OVERALL_HEIGHT = 80.0
BASE_THICKNESS = 10.0
FLANGE_WIDTH = 40.0
FLANGE_THICKNESS = 8.0
CLEARANCE_DIAMETER = 13.0
HOLE_SPACING = 50.0
CHAMFER_DISTANCE = 2.0
FILLET_RADIUS = 5.0
RIB_THICKNESS = 4.0
RIB_WIDTH = 6.0
RIB_SPACING = 12.0
BOSS_WIDTH = 20.0
BOSS_HOLE_DIAMETER = 10.0
BOSS_HEIGHT = 5.0
HOLE_DEPTH_EXTRA = 5.0

base = s3d.at(s3d.extrude("base plate", s3d.rect(OVERALL_WIDTH, OVERALL_HEIGHT, r=FILLET_RADIUS), BASE_THICKNESS), x=1.5, y=1.0)
flange = s3d.at(s3d.box("raised flange", FLANGE_WIDTH, FLANGE_WIDTH, FLANGE_THICKNESS), x=1.5, y=1.0, z=BASE_THICKNESS)
s3d.chamfer(flange, CHAMFER_DISTANCE, angle=30)
s3d.join(base, flange)
ribs = s3d.at(s3d.box("stiffening rib", RIB_WIDTH, RIB_THICKNESS, BASE_THICKNESS), on=s3d.grid(7, 7, RIB_SPACING, RIB_SPACING).move(x=-2.5, y=-3.0))
s3d.join(base, ribs)
boss = s3d.at(s3d.box("central boss", BOSS_WIDTH, BOSS_WIDTH, BOSS_HEIGHT), x=1.5, y=1.0, z=BASE_THICKNESS + FLANGE_THICKNESS)
s3d.hole(boss, BOSS_HOLE_DIAMETER)
s3d.join(base, boss)
s3d.hole(base, CLEARANCE_DIAMETER, on=[(-HOLE_SPACING / 2 + 1.5, 1.0), (HOLE_SPACING / 2 + 1.5, 1.0)])