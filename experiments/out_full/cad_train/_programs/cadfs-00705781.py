import sand3d as s3d

PLATE_LENGTH = 206.6
PLATE_WIDTH = 91.6
PLATE_THICKNESS = 5.0
EDGE_RADIUS = 5.0
ENGRAVING_DEPTH = 1.0

body = s3d.extrude("Mavic_Pro_Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.fillet(body, EDGE_RADIUS, edges="all")
lettering = s3d.extrude("MAVIC PRO engraving", s3d.text("MAVIC PRO", 10.0), ENGRAVING_DEPTH * 1.2)
s3d.at(lettering, z=PLATE_THICKNESS - ENGRAVING_DEPTH)
s3d.cut(body, lettering)