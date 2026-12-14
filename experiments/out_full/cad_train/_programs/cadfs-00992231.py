import sand3d as s3d

LEFT_X = -54.37
RIGHT_X = 57.84
BOTTOM_Y = -20.74
TOP_Y = 43.16
START_Z = 25.4
EXTRUSION_DEPTH = 80.518
EDGE_TREATMENT = 5.08
PART_WIDTH = RIGHT_X - LEFT_X
PART_HEIGHT = TOP_Y - BOTTOM_Y

part = s3d.box("ParametricPart", PART_WIDTH, PART_HEIGHT, EXTRUSION_DEPTH)
s3d.chamfer(part, EDGE_TREATMENT, edges="top")
s3d.fillet(part, EDGE_TREATMENT, edges="bottom")