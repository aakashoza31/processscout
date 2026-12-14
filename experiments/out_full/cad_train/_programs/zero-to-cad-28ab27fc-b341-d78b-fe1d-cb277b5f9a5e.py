import sand3d as s3d
PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 5.0
RIB_BASE = 30.0
RIB_HEIGHT = 15.0
RIB_THICKNESS = 4.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 0.5
HOLE_DIA = 4.0
HOLE_EDGE_DISTANCE = 10.0
BOSS_DIA = 12.0
BOSS_DEPTH = 2.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=FILLET_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIA, on=(HOLE_EDGE_DISTANCE, HOLE_EDGE_DISTANCE))
s3d.pocket(plate, s3d.circle(BOSS_DIA), depth=BOSS_DEPTH, on=plate.face("top"))
rib = s3d.extrude("Rib", s3d.poly([(-RIB_BASE/2, 0), (RIB_BASE/2, 0), (0, RIB_HEIGHT)]), RIB_THICKNESS, on=plate.face("top"))
s3d.join(plate, rib)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="bottom")