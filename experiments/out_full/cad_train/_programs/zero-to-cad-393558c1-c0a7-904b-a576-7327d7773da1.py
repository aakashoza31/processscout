import sand3d as s3d
OUTER_DIAMETER = 50.0
PLATE_THICKNESS = 5.0
CENTRAL_HOLE_DIAMETER = 8.0
COUNTERBORE_HOLE_DIAMETER = 0.9
COUNTERBORE_DIAMETER = 2.5
COUNTERBORE_DEPTH = 1.0
FILLET_RADIUS = 0.2
OUTER_FILLET = 0.5
NUM_COUNTERBORE_HOLES = 6
HOLE_PITCH_RADIUS = 15.0
RIB_WIDTH = 5.0
RIB_LENGTH = 20.0
RIB_THICKNESS = 2.0

plate = s3d.at(s3d.cylinder("Washer plate", OUTER_DIAMETER, PLATE_THICKNESS), z=RIB_THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
s3d.chamfer(plate, OUTER_FILLET, edges="top bottom")
frames = s3d.ring(NUM_COUNTERBORE_HOLES, HOLE_PITCH_RADIUS).move(z=RIB_THICKNESS + PLATE_THICKNESS)
s3d.hole(plate, COUNTERBORE_HOLE_DIAMETER, on=frames)
s3d.pocket(plate, s3d.circle(COUNTERBORE_DIAMETER), depth=COUNTERBORE_DEPTH, on=frames)
s3d.chamfer(plate, FILLET_RADIUS, edges="top")
rib_offset = OUTER_DIAMETER / 2 - RIB_WIDTH / 2
rib = s3d.box("Underside rib", RIB_WIDTH, RIB_LENGTH, RIB_THICKNESS)
rib = s3d.at(rib, x=rib_offset)
rib_image = s3d.transform(s3d.copy(rib), mirror="x")
s3d.join(plate, rib, rib_image)