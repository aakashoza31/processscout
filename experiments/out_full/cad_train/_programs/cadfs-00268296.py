import sand3d as s3d

END_TO_END_CENTERS = 100
HOLE_SPACING = 20
END_RADIUS = 9.5
HOLE_RADIUS = 5.5
COLLAR_RADIUS = 7.5
PLATE_THICKNESS = 3
COLLAR_HEIGHT = 5

plate = s3d.extrude("LinkPlate", s3d.slot(END_TO_END_CENTERS + 2 * END_RADIUS, 2 * END_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(6, 1, HOLE_SPACING))
collars = s3d.at(s3d.tube("Collars", 2 * COLLAR_RADIUS, 2 * HOLE_RADIUS, COLLAR_HEIGHT), on=s3d.grid(6, 1, HOLE_SPACING), z=PLATE_THICKNESS)
s3d.join(plate, collars)