import sand3d as s3d

BOX_LENGTH = 1
BOX_WIDTH = 1
BOX_HEIGHT = 1
CIRCLE_RADIUS = 0.5
EXTRUSION_LENGTH = 1

base = s3d.box("box", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
cylinder = s3d.at(s3d.cylinder("extruded_circle", CIRCLE_RADIUS * 2, EXTRUSION_LENGTH), z=BOX_HEIGHT / 2)
s3d.join(base, cylinder)