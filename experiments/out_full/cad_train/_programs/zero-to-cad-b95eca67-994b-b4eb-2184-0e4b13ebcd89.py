import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
FLANGE_WIDTH = 20.0
PLATE_THICKNESS = 5.0
FILLET_RADIUS = 2.5
HOLE_DIAMETER = 4.0
HOLE_SPACING = 15.0
HOLE_MARGIN = 10.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 4.0
RIB_SPACING = 30.0

overall_width = PLATE_WIDTH + FLANGE_WIDTH
plate = s3d.at(s3d.box("Plate", PLATE_LENGTH, overall_width, PLATE_THICKNESS), y=7.5)
s3d.fillet(plate, FILLET_RADIUS, edges="top")
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(5, 4, HOLE_SPACING, HOLE_SPACING).move(y=7.5))
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, PLATE_LENGTH, RIB_HEIGHT), y=-2.5)
s3d.join(plate, rib)