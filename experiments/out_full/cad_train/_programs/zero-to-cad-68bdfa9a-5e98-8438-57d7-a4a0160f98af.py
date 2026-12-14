import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_THICKNESS = 6.0
PLATE_HEIGHT = 50.0
BOSS_WIDTH = 30.0
BOSS_DEPTH = 20.0
BOSS_HEIGHT = 10.0
HOLE_CLEARANCE_DIAMETER = 5.5
CBORE_DIAMETER = 7.5
CBORE_DEPTH = 2.0
HOLE_SPACING_X = 15.0
HOLE_SPACING_Y = 12.0
GUSSET_THICKNESS = 4.0
GUSSET_LENGTH = 20.0
CHAMFER_DISTANCE = 1.0
FILLET_RADIUS = 0.5

plate = s3d.at(s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_THICKNESS), PLATE_HEIGHT), z=5)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="all")
boss = s3d.at(s3d.extrude("boss", s3d.rect(BOSS_WIDTH, BOSS_DEPTH), BOSS_HEIGHT), z=PLATE_HEIGHT + 5)
s3d.chamfer(boss, FILLET_RADIUS, edges="all")
s3d.join(plate, boss)
positive_profile = s3d.poly([(0, 0), (GUSSET_LENGTH / 2, 0), (GUSSET_LENGTH / 2, PLATE_HEIGHT + BOSS_HEIGHT)])
positive_gusset = s3d.extrude("positive gusset", positive_profile, GUSSET_THICKNESS, on=s3d.Frame((PLATE_WIDTH / 2 - GUSSET_THICKNESS, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.join(plate, positive_gusset)
negative_profile = s3d.poly([(0, 0), (-GUSSET_LENGTH / 2, 0), (-GUSSET_LENGTH / 2, PLATE_HEIGHT + BOSS_HEIGHT)])
negative_gusset = s3d.extrude("negative gusset", negative_profile, GUSSET_THICKNESS, on=s3d.Frame((-PLATE_WIDTH / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.join(plate, negative_gusset)
s3d.hole(plate, HOLE_CLEARANCE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_SPACING_X, 2 * HOLE_SPACING_Y), cbore=(CBORE_DIAMETER, CBORE_DEPTH))