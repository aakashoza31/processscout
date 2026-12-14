import sand3d as s3d
HALF_WIDTH = 42
HALF_HEIGHT = 27
CORNER_RADIUS = 3
PLATE_THICKNESS = 1.6
HOLE_RADIUS = 1.5
TAB_RADIUS = 4.5
plate = s3d.extrude("Plate", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS)
tabs = s3d.at(s3d.cylinder("Tab", 2 * TAB_RADIUS, PLATE_THICKNESS), on=[s3d.Frame((-39.5, 24.5, 0)), s3d.Frame((-39.5, -24.5, 0)), s3d.Frame((18.5, 24.5, 0)), s3d.Frame((18.5, -24.5, 0)), s3d.Frame((33.5, 24, 0)), s3d.Frame((33.5, -24, 0))])
s3d.join(plate, tabs)
s3d.hole(plate, 2 * HOLE_RADIUS, on=[s3d.Frame((-39.5, 24.5, 0)), s3d.Frame((-39.5, -24.5, 0)), s3d.Frame((18.5, 24.5, 0)), s3d.Frame((18.5, -24.5, 0)), s3d.Frame((33.5, 24, 0)), s3d.Frame((33.5, -24, 0)), s3d.Frame((-32.5, 21, 0)), s3d.Frame((-32.5, -21, 0))])