import sand3d as s3d

PLATE_SIDE = 80.0
PLATE_THICKNESS = 6.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 8.0
HOLE_CLEARANCE = HOLE_DIAMETER + 2.0
CBORE_DIAMETER = 10.0
CBORE_DEPTH = 2.0
CHAMFER_DISTANCE = 1.5
RIB_THICKNESS = 3.0
RIB_INSET = 8.0

plate = s3d.extrude("triangular_plate", s3d.polygon(3, PLATE_SIDE), PLATE_THICKNESS)
plate = s3d.at(plate, rz=90)
boss = s3d.at(s3d.cylinder("central_boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="all")