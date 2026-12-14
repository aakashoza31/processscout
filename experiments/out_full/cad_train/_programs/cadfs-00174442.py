import sand3d as s3d
X_LEFT = 76.2
X_RIGHT = 127.0
WALL = 3.175
HEIGHT = 50.8
DEPTH = 609.6
CHAMFER_WIDTH = 50.8
X_INNER = X_RIGHT - WALL
X_SPAN = X_RIGHT - X_LEFT
plate = s3d.extrude("ParametricSolid", s3d.poly([(-X_SPAN/2, -HEIGHT/2), (X_SPAN/2, -HEIGHT/2), (X_SPAN/2, HEIGHT/2), (X_SPAN/2-WALL, HEIGHT/2), (X_SPAN/2-WALL, -HEIGHT/2+WALL), (-X_SPAN/2, -HEIGHT/2+WALL)]), DEPTH)
plate = s3d.at(plate, z=0)
plate = s3d.chamfer(plate, CHAMFER_WIDTH, edges="top bottom")