import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 8.0
BOSS_RADIUS = 15.0
BOSS_HEIGHT = 6.0
CLEARANCE_HOLE_DIA = 6.0
CLEARANCE_HOLE_OFFSET_RADIUS = 30.0
CHAMFER_SIZE = 0.5
FILLET_RADIUS = 2.0
plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="side")
s3d.transform(plate, z=11)
boss = s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
boss = s3d.transform(boss, y=BOSS_HEIGHT, z=19, rx=90)
s3d.hole(plate, CLEARANCE_HOLE_DIA, depth=PLATE_THICKNESS, on=s3d.ring(4, CLEARANCE_HOLE_OFFSET_RADIUS).move(z=11))
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")