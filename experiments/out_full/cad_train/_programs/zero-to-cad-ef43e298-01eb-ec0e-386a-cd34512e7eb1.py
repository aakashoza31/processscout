import sand3d as s3d

BASE_WIDTH = 20
BASE_DEPTH = 20
BASE_HEIGHT = 5
ADD_WIDTH = 5
ADD_DEPTH = 5
ADD_HEIGHT = 5
ADD_X = 5
ADD_Y = 5
ADD_Z = 2.5

base = s3d.box("Base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
add = s3d.at(s3d.box("Add", ADD_WIDTH, ADD_DEPTH, ADD_HEIGHT), x=ADD_X, y=ADD_Y, z=ADD_Z)
s3d.join(base, add)