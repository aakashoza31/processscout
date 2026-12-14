import sand3d as s3d

LEG_LENGTH = 60
LEG_WIDTH = 30
LEG_THICKNESS = 8
POCKET_WIDTH = 12
POCKET_HEIGHT = 4

outer = s3d.extrude("Hollow rectangular leg", s3d.rect(LEG_THICKNESS, LEG_WIDTH), LEG_LENGTH)
outer = s3d.at(outer, x=-LEG_LENGTH / 2, z=LEG_THICKNESS / 2, ry=90)
inner = s3d.extrude("Rectangular passage", s3d.rect(POCKET_HEIGHT, POCKET_WIDTH), LEG_LENGTH + LEG_THICKNESS)
inner = s3d.at(inner, x=-(LEG_LENGTH + LEG_THICKNESS) / 2, z=LEG_THICKNESS / 2, ry=90)
s3d.cut(outer, inner)