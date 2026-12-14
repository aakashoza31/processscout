import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 10.0
EDGE_CHAMFER = 2.0
HOLE_DIAMETER = 8.0
HOLE_SPACING_X = 40.0
HOLE_SPACING_Y = 30.0
RIB_PROFILE_WIDTH = 10.0
RIB_PROFILE_LENGTH = 30.0
RIB_PROFILE_HEIGHT = 4.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = PLATE_LENGTH - 20.0
SLOT_DEPTH = 2.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=EDGE_CHAMFER), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y))
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=SLOT_DEPTH, on=plate.face("top"))
rib_x = PLATE_LENGTH / 2 - RIB_PROFILE_LENGTH / 2 - 10
ribs = s3d.at(s3d.box("Rib", RIB_PROFILE_WIDTH, RIB_PROFILE_LENGTH, RIB_PROFILE_HEIGHT), x=rib_x, z=-RIB_PROFILE_HEIGHT)
other_rib = s3d.transform(s3d.copy(ribs), mirror="x")
s3d.join(plate, ribs, other_rib)