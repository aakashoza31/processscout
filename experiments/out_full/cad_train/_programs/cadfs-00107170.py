import sand3d as s3d
OUTER_WIDTH = 65.0
OUTER_HEIGHT = 65.0
INNER_WIDTH = 60.0
INNER_HEIGHT = 60.0
DEPTH = 24.0
BACK_THICKNESS = 3.0
frame = s3d.box("Parametric_Recessed_Frame", OUTER_WIDTH, OUTER_HEIGHT, DEPTH)
cavity = s3d.box("cavity", INNER_WIDTH, INNER_HEIGHT, DEPTH - BACK_THICKNESS)
s3d.cut(frame, cavity)
