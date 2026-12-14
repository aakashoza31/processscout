import sand3d as s3d

BASE_WIDTH = 40
BASE_DEPTH = 60
BASE_HEIGHT = 5
FIN_WIDTH = 5
FIN_HEIGHT = 20

part = s3d.extrude("part", s3d.poly([(-BASE_WIDTH / 2, 0), (BASE_WIDTH / 2, 0), (BASE_WIDTH / 2, BASE_HEIGHT), (FIN_WIDTH / 2, BASE_HEIGHT), (FIN_WIDTH / 2, BASE_HEIGHT + FIN_HEIGHT), (-FIN_WIDTH / 2, BASE_HEIGHT + FIN_HEIGHT), (-FIN_WIDTH / 2, BASE_HEIGHT), (-BASE_WIDTH / 2, BASE_HEIGHT)]), BASE_DEPTH, both=True, on=s3d.Frame((0, 0, 0), normal=(0, -1, 0), up=(0, 0, 1)))