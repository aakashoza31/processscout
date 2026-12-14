import sand3d as s3d

THICKNESS = 2.972
LENGTH = 103.3
HEIGHT = 19.05

outline = s3d.poly([(-THICKNESS/2, -LENGTH/2), (THICKNESS/2, -LENGTH/2), (THICKNESS/2, LENGTH/2), (-THICKNESS/2, LENGTH/2)])
strip = s3d.extrude("strip", outline, HEIGHT)
