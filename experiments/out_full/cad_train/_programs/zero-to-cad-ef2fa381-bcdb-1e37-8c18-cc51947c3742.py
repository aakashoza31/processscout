import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 30.0
BASE_THICKNESS = 5.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 3.0

profile = s3d.poly([(-BASE_LENGTH / 2, 0), (BASE_LENGTH / 2, 0), (BASE_LENGTH / 2, BASE_THICKNESS), (RIB_WIDTH / 2, BASE_THICKNESS), (RIB_WIDTH / 2, BASE_THICKNESS + RIB_HEIGHT), (-RIB_WIDTH / 2, BASE_THICKNESS + RIB_HEIGHT), (-RIB_WIDTH / 2, BASE_THICKNESS), (-BASE_LENGTH / 2, BASE_THICKNESS)])
base = s3d.extrude("BaseWithRib", profile, BASE_WIDTH, both=True)
base = s3d.transform(base, rx=90)
base = s3d.at(base, z=BASE_WIDTH / 2)
