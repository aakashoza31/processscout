import sand3d as s3d

RAIL_LENGTH = 80.0
BASE_WIDTH = 30.0
BASE_HEIGHT = 15.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 10.0

profile = s3d.poly([
    (-BASE_WIDTH / 2, -BASE_HEIGHT / 2),
    (BASE_WIDTH / 2, -BASE_HEIGHT / 2),
    (BASE_WIDTH / 2, -RIB_HEIGHT / 2),
    (BASE_WIDTH / 2 + RIB_WIDTH, -RIB_HEIGHT / 2),
    (BASE_WIDTH / 2 + RIB_WIDTH, RIB_HEIGHT / 2),
    (BASE_WIDTH / 2, RIB_HEIGHT / 2),
    (BASE_WIDTH / 2, BASE_HEIGHT / 2),
    (-BASE_WIDTH / 2, BASE_HEIGHT / 2),
    (-BASE_WIDTH / 2, RIB_HEIGHT / 2),
    (-BASE_WIDTH / 2 - RIB_WIDTH, RIB_HEIGHT / 2),
    (-BASE_WIDTH / 2 - RIB_WIDTH, -RIB_HEIGHT / 2),
    (-BASE_WIDTH / 2, -RIB_HEIGHT / 2),
])
rail = s3d.extrude("Rail", profile, RAIL_LENGTH)