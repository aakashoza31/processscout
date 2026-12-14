import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
BORDER_RADIUS = 2.0
HOLE_DIAMETER = 6.0
HOLE_CLEARANCE = 12.0
CHAMFER_DISTANCE = 0.7
EMBOSS_DEPTH = 1.2
EMBOSS_FONTSIZE = 30.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0
RIB_OFFSET = 10.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.fillet(plate, BORDER_RADIUS, edges="bottom")
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="all")
s3d.hole(plate, HOLE_DIAMETER, on=[(HOLE_CLEARANCE, HOLE_CLEARANCE), (-HOLE_CLEARANCE, HOLE_CLEARANCE), (HOLE_CLEARANCE, -HOLE_CLEARANCE), (-HOLE_CLEARANCE, -HOLE_CLEARANCE)])
rib_length = PLATE_LENGTH - 2 * RIB_OFFSET
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, rib_length, RIB_HEIGHT), x=PLATE_WIDTH/2-RIB_THICKNESS/2, z=PLATE_THICKNESS-RIB_HEIGHT)
other_rib = s3d.transform(s3d.copy(ribs), mirror="x")
s3d.join(plate, ribs, other_rib)
lettering = s3d.extrude("Emboss", s3d.text("CAP", EMBOSS_FONTSIZE), EMBOSS_DEPTH)
lettering = s3d.at(lettering, z=PLATE_THICKNESS)
s3d.join(plate, lettering)