import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
HOLE_DIAMETER = 15.0
SHOULDER_DIAMETER = 30.0
SHOULDER_EXTRA = 4.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 1.0
RIB_OUTWARD = 6.0
RIB_THICKNESS = 4.0
RIB_CLEARANCE = 5.0

SHOULDER_RADIUS = SHOULDER_DIAMETER / 2
RIB_LENGTH = PLATE_LENGTH - 2 * (SHOULDER_DIAMETER / 2 + RIB_CLEARANCE)

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top bottom", angle=45)
shoulder = s3d.at(s3d.cylinder("shoulder", SHOULDER_DIAMETER, PLATE_THICKNESS + SHOULDER_EXTRA), z=0)
s3d.chamfer(shoulder, CHAMFER_SIZE, edges="top bottom", angle=45)
s3d.join(plate, shoulder)
s3d.hole(plate, HOLE_DIAMETER)
top_rib = s3d.at(s3d.box("top rib", RIB_LENGTH, RIB_THICKNESS, RIB_OUTWARD), z=PLATE_THICKNESS + SHOULDER_EXTRA)
bottom_rib = s3d.at(s3d.box("bottom rib", RIB_LENGTH, RIB_THICKNESS, RIB_OUTWARD), z=-RIB_OUTWARD)
s3d.join(plate, top_rib, bottom_rib)