import sand3d as s3d

PLATE_WIDTH = 203.2
PLATE_HEIGHT = 63.5
PLATE_THICKNESS = 6.35
HOLE_CENTER_X = 76.2
HOLE_CENTER_OFFSET = 0.0198
HOLE_CENTER_Y = 27.94
BOSS_RADIUS = 7.62
HOLE_RADIUS = 5.08
EDGE_FILLET = 2.54

centers = [s3d.Frame((-HOLE_CENTER_X + HOLE_CENTER_OFFSET, HOLE_CENTER_Y, 0)), s3d.Frame((HOLE_CENTER_X, HOLE_CENTER_Y, 0))]
plate = s3d.extrude("Patterson_plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
bosses = s3d.at(s3d.extrude("boss", s3d.circle(2 * BOSS_RADIUS), PLATE_THICKNESS), on=centers)
s3d.join(plate, bosses)
s3d.hole(plate, 2 * HOLE_RADIUS, on=centers)
s3d.fillet(plate, EDGE_FILLET)