import sand3d as s3d

PLATE_RADIUS = 375
PLATE_THICKNESS = 19.05
HOLE_RADIUS = 12.5
HOLE_OFFSET = 50

plate = s3d.cylinder("Plate", PLATE_RADIUS * 2, PLATE_THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.ring(4, HOLE_OFFSET, start=0, angle=360).turn(rz=45))