import sand3d as s3d

BASE_WIDTH = 41.43
BASE_DEPTH = 56.0
BASE_HEIGHT = 25.4
RAISE_HEIGHT = 25.4

base = s3d.box("Base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
raised = s3d.at(s3d.box("RaisedRegion", BASE_WIDTH / 2, BASE_DEPTH / 2, RAISE_HEIGHT), x=BASE_WIDTH / 4, y=BASE_DEPTH / 4, z=BASE_HEIGHT)
s3d.join(base, raised)