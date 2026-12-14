import sand3d as s3d

LEFT_X = 39.43
APEX_Y = 57.39
EXTRUSION_DEPTH = 3
CHAMFER_WIDTH = 5

triangle = s3d.poly([(-LEFT_X, -APEX_Y / 3), (0, 2 * APEX_Y / 3), (LEFT_X, -APEX_Y / 3)])
prism = s3d.extrude("ChamferedTriangle", triangle, EXTRUSION_DEPTH)
s3d.chamfer(prism, CHAMFER_WIDTH, edges="top")