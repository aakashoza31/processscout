import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 30.0
RIB_HEIGHT = 4.0
FILLET_RADIUS = 0.5
HOLE_DIAMETER = 5.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 20.0
STIFF_RIB_THICKNESS = 3.0
STIFF_RIB_HEIGHT = 2.0
RELIEF_RADIUS = 10.0

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
lobes = s3d.at(s3d.cylinder("lobe", 2 * RELIEF_RADIUS, PLATE_THICKNESS), on=s3d.grid(2, 2, PLATE_LENGTH - 30.0, PLATE_WIDTH))
s3d.join(plate, lobes)
rib = s3d.at(s3d.box("top rib", RIB_WIDTH, PLATE_LENGTH, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, rib)
stiffeners = s3d.at(s3d.box("underside stiffener", STIFF_RIB_THICKNESS, PLATE_LENGTH, STIFF_RIB_HEIGHT), y=PLATE_WIDTH / 4, z=-STIFF_RIB_HEIGHT)
other_stiffener = s3d.transform(s3d.copy(stiffeners), mirror="y")
s3d.join(plate, stiffeners, other_stiffener)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y))