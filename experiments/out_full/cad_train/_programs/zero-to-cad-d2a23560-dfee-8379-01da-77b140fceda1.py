import sand3d as s3d
BASE_WIDTH = 30.0
BASE_DEPTH = 20.0
BASE_THICKNESS = 5.0
RIB_WIDTH = 2.0
RIB_HEIGHT = 10.0
RIB_SPACING = 6.0
FILLET_RADIUS = 1.5
CHAMFER_DISTANCE = 0.8
base = s3d.box("Base", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="top")
ribs = s3d.at(s3d.box("Rib", BASE_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(1, 3, 0, RIB_SPACING))
ribs = s3d.at(ribs, z=BASE_THICKNESS)
s3d.join(base, ribs)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")