import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
HOLE_DIAMETER = 8.0
HOLE_SPACING = 20.0
GUSSET_HEIGHT = 30.0
GUSSET_THICKNESS = 4.0
CHAMFER_DISTANCE = 1.0
BOSS_DIAMETER = 10.0
BOSS_HEIGHT = 4.0
BOSS_MARGIN = 10.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
plate = s3d.at(plate, z=GUSSET_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(3, 3, HOLE_SPACING, HOLE_SPACING))
gusset = s3d.extrude("gusset", s3d.poly([(-PLATE_WIDTH / 2, 0), (PLATE_WIDTH / 2, 0), (0, -GUSSET_HEIGHT)]), GUSSET_THICKNESS)
gusset = s3d.at(gusset, z=GUSSET_THICKNESS, rx=180)
s3d.join(plate, gusset)
bosses = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), on=[s3d.Frame((PLATE_LENGTH / 2 - BOSS_MARGIN, PLATE_WIDTH / 2 - BOSS_MARGIN, GUSSET_THICKNESS)), s3d.Frame((-PLATE_LENGTH / 2 + BOSS_MARGIN, -PLATE_WIDTH / 2 + BOSS_MARGIN, GUSSET_THICKNESS))])
s3d.join(plate, bosses)
s3d.chamfer(plate, CHAMFER_DISTANCE)