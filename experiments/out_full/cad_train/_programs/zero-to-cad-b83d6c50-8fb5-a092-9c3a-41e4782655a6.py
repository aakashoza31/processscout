import sand3d as s3d

BOX_LENGTH = 30
BOX_WIDTH = 10
BOX_HEIGHT = 5
HOLE_DIAMETER = 8
FILLET_RADIUS = 0.5

solid = s3d.box("solid", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
s3d.hole(solid, HOLE_DIAMETER)
s3d.fillet(solid, FILLET_RADIUS, edges="hole")