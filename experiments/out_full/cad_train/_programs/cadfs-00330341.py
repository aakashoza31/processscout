import sand3d as s3d

WIDTH = 600
LOWER_HEIGHT = 700
TOTAL_HEIGHT = 800
CHAMFER_RUN = 100
EXTRUSION_DEPTH = 600

profile = s3d.poly([(-WIDTH / 2, 0), (WIDTH / 2, 0), (WIDTH / 2, TOTAL_HEIGHT), (-WIDTH / 2 + CHAMFER_RUN, TOTAL_HEIGHT), (-WIDTH / 2, LOWER_HEIGHT)])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)