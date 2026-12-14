import sand3d as s3d

FRONT_WIDTH = 60.0
FRONT_HEIGHT = 30.0
REAR_WIDTH = 20.0
REAR_HEIGHT = 15.0
FAIRING_LENGTH = 80.0
SECTION_COUNT = 5
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
POCKET_RADIUS = 5.0

fairing = s3d.loft("Fairing",
    s3d.at(s3d.rect(FRONT_WIDTH, FRONT_HEIGHT), z=0),
    s3d.at(s3d.rect(REAR_WIDTH, REAR_HEIGHT), z=FAIRING_LENGTH),
)
s3d.fillet(fairing, FILLET_RADIUS, edges="start")
s3d.chamfer(fairing, CHAMFER_DISTANCE, edges="end")