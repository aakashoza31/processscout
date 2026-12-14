import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
HEIGHT = 40.0
WALL_THICKNESS = 5.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 6.0
RIB_COUNT = 6
BASE_FILLET = 1.0
body = s3d.cylinder("ParametricPart", OUTER_DIAMETER, HEIGHT)
s3d.hole(body, INNER_DIAMETER)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, HEIGHT, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2 + RIB_HEIGHT / 2), z=0, anchor="bottom")
s3d.join(body, ribs)
s3d.fillet(body, BASE_FILLET, edges="all")