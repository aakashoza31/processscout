import sand3d as s3d

HORIZONTAL_LEG = 70.0
VERTICAL_LEG = 50.0
LEG_THICKNESS = 16.0

plate = s3d.extrude("CutPlate", s3d.poly([(-43.0, -33.0), (43.0, -33.0), (43.0, 4.0), (4.0, 4.0), (4.0, 33.0), (-43.0, 33.0)]), LEG_THICKNESS)