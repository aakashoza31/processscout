import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 30.0
RIB_HEIGHT = 12.0
RIB_THICKNESS = 5.0
CHAMFER_DISTANCE = 0.8
HOLE_DIAMETER = 4.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS)
rib = s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
part = s3d.join(plate, rib)
s3d.chamfer(part, CHAMFER_DISTANCE, edges="side")
s3d.hole(part, HOLE_DIAMETER, on=[(-20, 0), (20, 0)])