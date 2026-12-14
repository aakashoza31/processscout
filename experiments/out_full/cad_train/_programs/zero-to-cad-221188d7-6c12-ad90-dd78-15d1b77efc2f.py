import sand3d as s3d
TOOTH_PITCH = 6.0
TOOTH_DEPTH = 4.0
TOOTH_TIP = 2.0
EXTRUSION_HEIGHT = 5
TWIST_ANGLE = -30
profile = s3d.poly([(-TOOTH_PITCH / 2, 0), (-TOOTH_PITCH / 2, TOOTH_DEPTH), (0, TOOTH_DEPTH + TOOTH_TIP), (TOOTH_PITCH / 2, TOOTH_DEPTH), (TOOTH_PITCH / 2, 0)])
twisted_profile = s3d.extrude("TwistedProfile", profile, EXTRUSION_HEIGHT, twist=TWIST_ANGLE)