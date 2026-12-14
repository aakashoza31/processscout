import sand3d as s3d

LEG_LENGTH = 80.0
LEG_THICKNESS = 10.0
PROFILE_HEIGHT = 12.0
CHAMFER_SIZE = 1.0

base = s3d.extrude("L_angle_base", s3d.poly([(-40, -40), (40, -40), (40, -30), (-30, -30), (-30, 40), (-40, 40)], chamfer=CHAMFER_SIZE), PROFILE_HEIGHT)