import sand3d as s3d

PLATE_THICKNESS = 3.175
PLATE_HEIGHT = 38.1
PLATE_WIDTH = 31.75
EXTRUSION_OFFSET = 25.4
HOLE_RADIUS = 1.7145

plate = s3d.extrude("Plate", s3d.rect(PLATE_HEIGHT, PLATE_WIDTH), PLATE_THICKNESS, both=True)
plate = s3d.at(plate, rx=90, rz=90, z=PLATE_WIDTH / 2)
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.Frame(origin=(0, -26.97 - (-49.19 + PLATE_HEIGHT / 2), 15.875), normal=(1, 0, 0)))