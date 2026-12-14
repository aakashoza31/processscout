import sand3d as s3d

PAD_SIZE = 30.0
PAD_THICKNESS = 5.0
PLATE_SIZE = 80.0
PLATE_THICKNESS = 5.0
TOTAL_HEIGHT = 30.0
LOFT_STEPS = 5
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 15.0
RIB_DEPTH = 4.0

body = s3d.loft("LoftedBody",
    s3d.at(s3d.rect(PAD_SIZE, PAD_SIZE), z=0),
    s3d.at(s3d.rect(40.0, 40.0), z=6.0),
    s3d.at(s3d.rect(50.0, 50.0), z=12.0),
    s3d.at(s3d.rect(60.0, 60.0), z=18.0),
    s3d.at(s3d.rect(70.0, 70.0), z=24.0),
    s3d.at(s3d.rect(PLATE_SIZE, PLATE_SIZE), z=TOTAL_HEIGHT))
rib = s3d.at(s3d.extrude("ReinforcingRib", s3d.rect(RIB_WIDTH, RIB_HEIGHT, chamfer=CHAMFER_DISTANCE), RIB_DEPTH), z=TOTAL_HEIGHT)
s3d.join(body, rib)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))