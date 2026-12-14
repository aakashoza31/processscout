import sand3d as s3d
PLATE_SIDE = 127.0
PLATE_THICKNESS = 12.7
HOLE_RADIUS = 37.719
CHAMFER_WIDTH = 6.35
plate = s3d.extrude("ChamferedSquarePlate", s3d.rect(PLATE_SIDE, PLATE_SIDE), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS)