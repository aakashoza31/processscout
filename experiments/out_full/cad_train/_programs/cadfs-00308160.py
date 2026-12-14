import sand3d as s3d
BASE_WIDTH = 101.6
BASE_DEPTH = 88.9
BASE_HEIGHT = 50.8
RAISED_HEIGHT = 25.4
base = s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_DEPTH), BASE_HEIGHT)
e4 = s3d.extrude("RaisedRegionE4", s3d.poly([(-50.8, 44.45), (12.7, 44.45), (-38.1, -44.45), (-50.8, -44.45)]), RAISED_HEIGHT)
e5 = s3d.extrude("RaisedRegionE5", s3d.poly([(50.8, 44.45), (50.8, -44.45), (25.4, -44.45), (50.8, -6.35)]), RAISED_HEIGHT)
e4 = s3d.at(e4, z=BASE_HEIGHT)
e5 = s3d.at(e5, z=BASE_HEIGHT)
s3d.join(base, e4, e5)