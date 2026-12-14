import sand3d as s3d

LENGTH = 300.0
HEIGHT = 150.0
DEPTH = 70.0
EXTRUSION_OFFSET = 25.0
LARGE_RADIUS = 50.0
SMALL_RADIUS = 5.0
EDGE_RADIUS = 2.0

block = s3d.box("Extruded and filleted rectangle", LENGTH, HEIGHT, DEPTH)
s3d.fillet(block, SMALL_RADIUS, edges="side")
s3d.chamfer(block, LARGE_RADIUS, edges="top")
s3d.fillet(block, EDGE_RADIUS)
