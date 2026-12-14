import sand3d as s3d

LEG_LENGTH = 70
LEG_WIDTH = 30
PLATE_THICKNESS = 3

plate = s3d.extrude("base_plate", s3d.poly([(-LEG_LENGTH / 2, -85 / 2), (LEG_LENGTH / 2, -85 / 2), (LEG_LENGTH / 2, -12.5), (30, -12.5), (30, 85 / 2), (0, 85 / 2), (0, -12.5), (-LEG_LENGTH / 2, -12.5)]), PLATE_THICKNESS)
