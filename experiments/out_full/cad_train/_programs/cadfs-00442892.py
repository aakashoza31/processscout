import sand3d as s3d

WIDTH = 80.58
HEIGHT = 52.65
DEPTH = 66.37
CHAMFER_WIDTH = 5.08

body = s3d.box("ChamferedExtrusion", WIDTH, HEIGHT, DEPTH)
s3d.chamfer(body, CHAMFER_WIDTH, edges="bottom")