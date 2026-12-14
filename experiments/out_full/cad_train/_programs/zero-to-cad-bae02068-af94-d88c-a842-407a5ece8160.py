import sand3d as s3d

BOX_LENGTH = 30
BOX_WIDTH = 30
BOX_HEIGHT = 10
CHAMFER_SIZE = 0.5

solid = s3d.box("ChamferedBox", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
s3d.chamfer(solid, CHAMFER_SIZE)