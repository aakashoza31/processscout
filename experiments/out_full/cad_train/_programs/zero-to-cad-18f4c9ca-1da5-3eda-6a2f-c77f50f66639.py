import sand3d as s3d
BRACE_LENGTH = 80.0
BRACE_WIDTH = 40.0
BRACE_THICKNESS = 10.0
CHAMFER_SIZE = 0.5

brace = s3d.box("brace", BRACE_LENGTH, BRACE_WIDTH, BRACE_THICKNESS)
s3d.chamfer(brace, CHAMFER_SIZE, edges="all")