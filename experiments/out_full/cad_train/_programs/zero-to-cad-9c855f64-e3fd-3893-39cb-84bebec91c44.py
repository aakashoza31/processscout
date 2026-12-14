import sand3d as s3d

WIDTH = 70
DEPTH = 40
EXTRUDE_HEIGHT = 8

profile = s3d.poly([(-35, -20), (35, -20), (35, 20), (0, 20), (0, 0), (-35, 20)])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUDE_HEIGHT)