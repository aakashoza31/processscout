import sand3d as s3d

PLATE_WIDTH = 101.6
PLATE_HEIGHT = 139.7
PLATE_DEPTH = 25.4
BOSS_RADIUS = 6.35
BOSS_DEPTH = 25.4
CONTACT_OVERLAP = 0.01

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH)
bosses = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_DEPTH + CONTACT_OVERLAP), x=0, y=0, z=PLATE_DEPTH - CONTACT_OVERLAP)
bosses = s3d.at(bosses, on=[s3d.Frame((31.31, 46.63, 0)), s3d.Frame((-24.94, -42.5, 0))])
s3d.join(plate, bosses)