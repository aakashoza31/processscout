import sand3d as s3d

WIDTH = 50.0
DEPTH = 100.0
ARM = 20.0
EXTRUSION_DEPTH = 50.0
CHAMFER_WIDTH = 1.0

profile = s3d.poly([(-25, -50), (25, -50), (25, -30), (-5, -30), (-5, 50), (-25, 50)])
part = s3d.extrude("Chamfered extrusion", profile, EXTRUSION_DEPTH)
s3d.chamfer(part, CHAMFER_WIDTH, edges="top")