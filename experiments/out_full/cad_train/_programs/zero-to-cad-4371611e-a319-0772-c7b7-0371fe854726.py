import sand3d as s3d
PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 5.0
HOLE_DIAMETER = 5.0
CENTRAL_BOSS_HEIGHT = 3.0
BEVEL_CHAMFER = 2.0
SLOT_WIDTH = 8.0
NOTCH_INNER_Y = 18.0
PLATE = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, chamfer=BEVEL_CHAMFER), PLATE_THICKNESS)
NOTCH = s3d.extrude("Notch cutter", s3d.poly([(-6, 30), (6, 30), (4, 28), (4, 18), (2, 16), (-2, 16), (-4, 18), (-4, 28)]), PLATE_THICKNESS)
NOTCH = s3d.at(NOTCH, z=0)
BOTTOM_NOTCH = s3d.transform(s3d.copy(NOTCH), mirror="y")
s3d.cut(PLATE, NOTCH, BOTTOM_NOTCH)
s3d.hole(PLATE, HOLE_DIAMETER, depth=PLATE_THICKNESS - CENTRAL_BOSS_HEIGHT, on=s3d.Frame((0, 0, 0), normal=(0, 0, -1)))