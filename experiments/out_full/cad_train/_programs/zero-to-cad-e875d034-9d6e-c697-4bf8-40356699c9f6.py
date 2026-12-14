import sand3d as s3d

BASE_WIDTH = 60.0
BASE_HEIGHT = 80.0
TOP_WIDTH = 40.0
TOP_HEIGHT = 80.0
SUPPORT_HEIGHT = 70.0
CORE_HOLE_RADIUS = 8.0

profile = s3d.poly([(-BASE_WIDTH / 2, 0), (BASE_WIDTH / 2, 0), (TOP_WIDTH / 2, SUPPORT_HEIGHT), (-TOP_WIDTH / 2, SUPPORT_HEIGHT)])
support = s3d.extrude("Support", profile, BASE_HEIGHT)
support = s3d.transform(support, y=BASE_HEIGHT / 2, rx=90)
s3d.hole(support, CORE_HOLE_RADIUS * 2, on=s3d.Frame((0, 0, SUPPORT_HEIGHT)))