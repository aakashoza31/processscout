import sand3d as s3d

BASE_DIAMETER = 50.0
BASE_HEIGHT = 20.0
CHAMFER_DISTANCE = 0.5

body = s3d.cylinder("GearBody", BASE_DIAMETER, BASE_HEIGHT)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top")