import sand3d as s3d

BASE_WIDTH = 20.0
BASE_LENGTH = 30.0
BASE_HEIGHT = 2.0
BASE_CORNER_RADIUS = 2.0
TOP_WIDTH = 17.0
TOP_LENGTH = 27.0
TOP_HEIGHT = 5.0
TOP_CORNER_RADIUS = 2.0
BOTTOM_FILLET = 0.5
TOP_CHAMFER = 0.5

flange = s3d.extrude("flange", s3d.rect(BASE_WIDTH, BASE_LENGTH, r=BASE_CORNER_RADIUS), BASE_HEIGHT)
s3d.chamfer(flange, BOTTOM_FILLET, edges="bottom")
raised = s3d.extrude("raised", s3d.rect(TOP_WIDTH, TOP_LENGTH, r=TOP_CORNER_RADIUS), TOP_HEIGHT, on=s3d.Frame((0, 0, BASE_HEIGHT)))
s3d.chamfer(raised, TOP_CHAMFER, edges="top")
s3d.join(flange, raised)