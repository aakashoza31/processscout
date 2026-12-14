import sand3d as s3d

ROD_RADIUS = 5.0
ROD_LENGTH = 100.0
PLATE_WIDTH = 5.0
PLATE_HEIGHT = 25.0
PLATE_DEPTH = 25.0
PLATE_CORNER_RADIUS = 7.0
HOLE_RADIUS = 3.0

rod = s3d.cylinder("rod", 2 * ROD_RADIUS, ROD_LENGTH)
plate = s3d.extrude("plate", s3d.rect(PLATE_HEIGHT, PLATE_DEPTH, r=PLATE_CORNER_RADIUS), PLATE_WIDTH,
                    on=s3d.Frame(origin=(-PLATE_WIDTH / 2, 0, ROD_LENGTH + PLATE_DEPTH / 2), normal=(1, 0, 0), up=(0, 0, 1)))
part = s3d.join(rod, plate)
s3d.hole(part, 2 * HOLE_RADIUS, on=s3d.Frame(origin=(0, 0, ROD_LENGTH + PLATE_DEPTH / 2), normal=(1, 0, 0)))