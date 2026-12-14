import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 8.0
RIB_HEIGHT = 30.0
RIB_THICKNESS = 6.0
RIB_EXTENSION = 20.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 2.0

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="side")
ribs = s3d.extrude("ribs", s3d.rect(BASE_LENGTH, RIB_THICKNESS), RIB_HEIGHT)
ribs = s3d.at(ribs, y=BASE_WIDTH / 2 - RIB_THICKNESS / 2, z=BASE_THICKNESS)
rib_image = s3d.transform(s3d.copy(ribs), mirror="y")
feet = s3d.box("feet", RIB_EXTENSION, RIB_THICKNESS, RIB_THICKNESS)
feet = s3d.chamfer(feet, CHAMFER_DISTANCE, edges="top")
feet = s3d.at(feet, y=BASE_WIDTH / 2, z=BASE_THICKNESS + RIB_HEIGHT)
foot_image = s3d.transform(s3d.copy(feet), mirror="y")
s3d.join(base, ribs, rib_image, feet, foot_image)
