import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
FILLET_RADIUS = 5.0
APERTURE_LENGTH = 40.0
APERTURE_WIDTH = 30.0
HOLE_DIAMETER = 6.0
HOLE_COUNTERBORE_DIAMETER = 10.0
HOLE_COUNTERBORE_DEPTH = 2.0
HOLE_SPACING = 20.0
CHAMFER_DISTANCE = 1.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 4.0
RIB_OFFSET = 10.0

plate_height = PLATE_THICKNESS * 2
plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=FILLET_RADIUS), plate_height)
aperture = s3d.extrude("Aperture", s3d.rect(APERTURE_LENGTH, APERTURE_WIDTH, chamfer=CHAMFER_DISTANCE), plate_height)
s3d.cut(plate, aperture)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), on=[s3d.Frame((0, PLATE_WIDTH / 2 - RIB_OFFSET, plate_height)), s3d.Frame((0, -PLATE_WIDTH / 2 + RIB_OFFSET, plate_height)), s3d.Frame((PLATE_LENGTH / 2 - RIB_OFFSET, 0, plate_height)), s3d.Frame((-PLATE_LENGTH / 2 + RIB_OFFSET, 0, plate_height))])
s3d.join(plate, ribs)