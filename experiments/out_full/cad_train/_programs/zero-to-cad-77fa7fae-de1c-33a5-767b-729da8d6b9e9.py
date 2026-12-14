import sand3d as s3d

BOX_WIDTH = 20
BOX_DEPTH = 20
BOX_HEIGHT = 5
CIRCLE_RADIUS = 3
EXTRUSION_LENGTH = 5

base = s3d.box("Base", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
boss = s3d.at(s3d.cylinder("CircularExtrusion", CIRCLE_RADIUS * 2, EXTRUSION_LENGTH), z=BOX_HEIGHT)
s3d.join(base, boss)