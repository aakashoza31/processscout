import sand3d as s3d

PLATE_LENGTH = 80
PLATE_WIDTH = 60
PLATE_THICKNESS = 5
NOTCH_LENGTH = 20
NOTCH_WIDTH = 10
CIRCULAR_DIA = 40
FILLET_RADIUS = 1
CHAMFER_DIST = 0.5
HOLE_DIAMETER = 5.5
HOLE_SPACING = 30
RIB_HEIGHT = 2
RIB_THICKNESS = 5
RIB_OFFSET = 5

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.cut(plate, s3d.at(s3d.box("notch", NOTCH_LENGTH, NOTCH_WIDTH, PLATE_THICKNESS), y=-PLATE_WIDTH / 2 + NOTCH_WIDTH / 2, z=0))
s3d.hole(plate, CIRCULAR_DIA)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))
rib_length = PLATE_LENGTH - 2 * RIB_OFFSET
rib_y = PLATE_WIDTH / 2 - RIB_OFFSET - RIB_THICKNESS / 2
rib = s3d.at(s3d.box("rib", rib_length, RIB_THICKNESS, RIB_HEIGHT), y=rib_y, z=PLATE_THICKNESS)
s3d.join(plate, rib)
s3d.fillet(plate, FILLET_RADIUS, edges="top")
s3d.chamfer(plate, CHAMFER_DIST, edges="cut")