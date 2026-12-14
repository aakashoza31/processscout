import sand3d as s3d

HEX_RADIUS = 45
HEX_CORNER_FILLET = 5
PLATE_THICKNESS = 6

plate = s3d.extrude("RoundedHexPlate", s3d.polygon(6, HEX_RADIUS), PLATE_THICKNESS)
s3d.fillet(plate, HEX_CORNER_FILLET, edges="side")